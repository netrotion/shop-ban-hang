"""Aetherfall: Biên Niên Sử Tinh Giới (Terraria 3D2D) — Master Campaign & Progression Blueprint Seeder.

Generates the complete, richly cross-linked Obsidian Knowledge Graph expansion in `vault/`:
  - 00-Brain/03-Campaign-Master-Scenario.md (Master End-to-End Playbook: Lv 1 -> Phá Đảo)
  - 00-Brain/04-Campaign-Roadmap.canvas (Native Obsidian Visual Campaign Whiteboard)
  - 00-Brain/00-MOC-Gameplay-Graph.md (Updated Master Hub)
  - 09-Campaign-Modes/ (3 Stages: Begin Journey Mode, Pre-Hard Mode, Hard Mode)
  - 10-NPCs-and-Quests/ (6 Interactive Town NPCs)
  - 11-Dungeons-and-Portals/ (12 Progression-Gated Dungeon Portals with 0% -> 100% Resonance Gauge)
  - 05-Enemies-and-Bosses/Story-Bosses/ & Event-Bosses/ (12 Story Bosses incl. boss_malakor + 7 Optional Event Bosses)
  - 07-Systems/ (4 Core Grind & Endgame Progression Systems)

Preserves 100% `GameData` sync (`entity_type: item` and `recipe` untouched) and 0 broken [[wikilinks]].
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
VAULT_DIR = ROOT / "vault"


def _dump_note(frontmatter: dict[str, Any], body: str) -> str:
    fm_str = yaml.safe_dump(
        frontmatter,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=120,
    ).strip()
    return f"---\n{fm_str}\n---\n\n{body.strip()}\n"


def _write_note(rel_path: str, frontmatter: dict[str, Any], body: str) -> None:
    p = VAULT_DIR / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(_dump_note(frontmatter, body), encoding="utf-8")


def _write_json(rel_path: str, data: dict[str, Any]) -> None:
    p = VAULT_DIR / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


# ==============================================================================
# 1. CAMPAIGN MODES (3 STAGES: BEGIN JOURNEY -> PRE-HARD MODE -> HARD MODE)
# ==============================================================================
def build_campaign_modes() -> None:
    modes = [
        (
            "09-Campaign-Modes/mode_1_begin_journey.md",
            {
                "id": "mode_1_begin_journey",
                "entity_type": "campaign_mode",
                "name": "Giai Đoạn 1: Begin Journey Mode — Khởi Hành Tinh Giới",
                "stage_order": 1,
                "level_range": "1–20",
                "hp_range": "100 -> 200 HP",
                "gear_tier": "Tier 0 – Tier 2 (Gỗ / Đồng / Sắt / Mộ Cổ)",
                "story_boss_count": 3,
                "event_boss_count": 2,
                "unlocks_mode": "mode_2_pre_hardmode",
                "tags": ["campaign", "hub", "mode/begin-journey"],
            },
            """# Giai Đoạn 1: Begin Journey Mode — Khởi Hành Tinh Giới (`mode_1_begin_journey`)

> **Tầm nhìn trải nghiệm**: 2–4 giờ đầu tiên siêu mượt, giúp người chơi nắm vững 3 góc nhìn `[V]`, di chuyển/lướt né [[skill_dash]], chặt gỗ/đào quặng, dựng căn cứ tại **Thánh Địa Khởi Nguyên**, chiêu mộ NPC đầu tiên và lần đầu cảm nhận cảm giác chinh phục **Cổng Hầm Ngục -> Thanh Đồng Điệu 100% -> Đánh Boss 2D3D**!

## 1. Bối Cảnh Kịch Bản
Người chơi (có thể hóa thân giữa 7 nhân vật 24-view: [[hero_unicorn]], [[hero_chiikawa]], [[hero_hachiware]], [[hero_usagi]], [[hero_purin]], [[hero_wanderer]], [[hero_vanguard]]) tỉnh giấc trên **Mặt Phẳng Thánh Địa Khởi Nguyên** cùng Tinh Linh [[companion_gemini]]. Bầu trời vẫn còn trong trẻo nhưng **Trụ Tinh Giới Trung Tâm** đã nứt vỡ, 3 Mảnh Ấn Khởi Nguyên bị cuốn vào 3 Cổng Hầm Ngục sơ cấp xung quanh. [[npc_elder_lumina]] giao sứ mệnh đầu tiên: dựng lò rèn, khôi phục 3 Mảnh Ấn và đánh thức Cổng Không Gian.

## 2. Lộ Trình Cày Cuốc Từng Bước (Cấp 1 → 20)
1. **Khởi đầu căn cứ (Cấp 1–5)**:
   - Dùng [[sword_explorer]] và [[pickaxe_copper]] thu thập [[item_wood]] & [[item_stone]], dựng [[station_workbench]] ([[item_workbench]]) và [[station_furnace]] ([[item_furnace]]), thắp sáng bằng [[item_torch]].
   - Xây 2 căn nhà cơ bản trong Thánh Địa để mời [[npc_bobo_merchant]] và [[npc_lyra_huntress]] tới định cư.
2. **Chinh phục Cổng 1 (Cấp 5–10)**:
   - Bước vào [[dungeon_01_emerald_grove]] — farm [[mob_slime]], thu [[item_gel]] & [[item_ore_copper]], nhặt Trái Tim Pha Lê đầu tiên (`100 -> 140 HP`).
   - Đạt **100% Tiến Độ Hầm Ngục** → Đánh bại Boss Hành Trình #1 [[boss_s1_prism_slime_emperor]] để nhận Mảnh Ấn #1 + Giày Bật Nhảy.
3. **Chinh phục Cổng 2 & Giải Cứu Thợ Rèn (Cấp 10–15)**:
   - Mở khóa [[dungeon_02_rusted_quarry]] — farm [[item_ore_iron]], nung [[item_bar_iron]] để rèn [[pickaxe_iron]] và [[sword_rune]].
   - Ở mốc **50% tiến độ**, phá lồng giam giải cứu [[npc_torin_blacksmith]] → mở tính năng **Tẩy Phụ Trội (Reforge)** và cường hóa vũ khí!
   - Đạt **100% tiến độ** → Đánh bại Boss Hành Trình #2 [[boss_s2_astral_watcher_oculus]] để nhận Mảnh Ấn #2 + Khiên Lướt Phản Đòn sơ cấp.
4. **Sự kiện tùy chọn & Chuẩn bị (Cấp 14–18)**:
   - Làm nhiệm vụ săn quái tại [[npc_lyra_huntress]], hoặc thử thách 2 **Boss Sự Kiện (không bắt buộc)** để kiếm đồ độc quyền mạnh vượt cấp: [[boss_e1_sakura_stag_kami]] và [[boss_e2_bloodmoon_jester]].
5. **Chinh phục Cổng 3 & Mở Cửa Sang Pre-Hard Mode (Cấp 16–20)**:
   - Tiến vào [[dungeon_03_whispering_catacombs]] — thu [[item_lens]], mở khóa rương Giày Lướt Đôi & Móc Câu Sắt.
   - Đạt **100% tiến độ** → Đánh bại Boss Hành Trình #3 [[boss_s3_warden_graveknight]]. Khi Mảnh Ấn #3 trở về Trụ Tinh Giới, [[npc_chronos_gatekeeper]] thức tỉnh và khai mở cánh cổng sang [[mode_2_pre_hardmode]]!

## 3. Danh Sách Cổng Hầm Ngục & Boss Giai Đoạn 1
| Loại | Node Liên Kết | Vai Trò / Điều Kiện |
| --- | --- | --- |
| Cổng 1 | [[dungeon_01_emerald_grove]] | Farm XP, Gel, Đồng → Boss #1 |
| Cổng 2 | [[dungeon_02_rusted_quarry]] | Farm Sắt, giải cứu [[npc_torin_blacksmith]] → Boss #2 |
| Cổng 3 | [[dungeon_03_whispering_catacombs]] | Farm Hồn Cốt, rương phụ kiện → Boss #3 |
| **Boss Hành Trình #1** | [[boss_s1_prism_slime_emperor]] | Bắt buộc (100% Cổng 1) |
| **Boss Hành Trình #2** | [[boss_s2_astral_watcher_oculus]] | Bắt buộc (100% Cổng 2) |
| **Boss Hành Trình #3** | [[boss_s3_warden_graveknight]] | Bắt buộc (100% Cổng 3 — Mở [[mode_2_pre_hardmode]]) |
| *Boss Sự Kiện #1* | [[boss_e1_sakura_stag_kami]] | Tùy chọn — Đêm Đom Đóm / Mùa Hoa Anh Đào |
| *Boss Sự Kiện #2* | [[boss_e2_bloodmoon_jester]] | Tùy chọn — Đêm Huyết Nguyệt Sơ Cấp |

- Giai đoạn tiếp theo: [[mode_2_pre_hardmode]]
- Liên kết trung tâm: [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[sys_dungeon_portals_and_progress]]
""",
        ),
        (
            "09-Campaign-Modes/mode_2_pre_hardmode.md",
            {
                "id": "mode_2_pre_hardmode",
                "entity_type": "campaign_mode",
                "name": "Giai Đoạn 2: Pre-Hard Mode — Kỷ Nguyên Rạn Nứt",
                "stage_order": 2,
                "level_range": "21–50",
                "hp_range": "200 -> 400 HP",
                "gear_tier": "Tier 3 – Tier 4 (Bào Tử / Aether / Long Huyết / Dung Nham)",
                "story_boss_count": 4,
                "event_boss_count": 2,
                "unlocks_mode": "mode_3_hardmode",
                "tags": ["campaign", "hub", "mode/pre-hardmode"],
            },
            """# Giai Đoạn 2: Pre-Hard Mode — Kỷ Nguyên Rạn Nứt (`mode_2_pre_hardmode`)

> **Tầm nhìn trải nghiệm**: Giai đoạn bùng nổ build nhân vật & đa dạng chiến thuật! Người chơi khám phá 4 sinh cảnh Hầm Ngục sâu, sở hữu [[pickaxe_aether]], [[armor_vanguard]], [[staff_starlight]], đối đầu trực diện [[boss_malakor]] để đoạt [[sword_bloodmoon]], trước khi tiến xuống **Lò Rèn Địa Tâm** phá vỡ Phong Ấn Thế Giới mở ra [[mode_3_hardmode]].

## 1. Bối Cảnh Kịch Bản
Sau khi hạ [[boss_s3_warden_graveknight]], [[npc_chronos_gatekeeper]] phát hiện các vết nứt Hư Không và Mạch Tinh Thể Aether đang ăn sâu xuống lòng đất. Ở tầng sâu nhất của Lò Rèn Địa Tâm, pháo đài sống [[boss_s7_magma_bastion_vulcan]] đang khóa chặt dòng chảy Tinh Hà cổ đại — đồng thời kìm giữ cả sức mạnh Hắc Ám lẫn Tinh Quang của thế giới. Muốn tiến hóa tối thượng, người chơi phải đủ mạnh để đánh sập bức tường địa tâm ấy!

## 2. Lộ Trình Cày Cuốc Từng Bước (Cấp 21 → 50)
1. **Chinh phục Động Bào Tử & Mở Giả Kim (Cấp 21–28)**:
   - Mở [[dungeon_04_spore_hive_caverns]] qua [[npc_chronos_gatekeeper]].
   - Ở **50% tiến độ**, giải cứu [[npc_mira_alchemist]] → mở hệ thống **Thuốc Buff Đột Biến** (Da Sắt, Hồi Phục, Nhìn Quặng, Chí Mạng) & **Hương Triệu Hồi Sự Kiện**.
   - Đạt **100%** → Hạ Boss Hành Trình #4 [[boss_s4_vespera_matriarch]], thu Mật Pha Lê & nâng Max HP lên `260–300 HP`.
2. **Đào Tinh Thể Aether & Nâng Cấp Tối Đa Pre-Hardmode (Cấp 28–36)**:
   - Tiến vào [[dungeon_05_aether_crystal_grotto]] — dùng [[pickaxe_iron]] (Power 70) khai thác [[item_crystal_aether]] và săn [[mob_golem]].
   - Nung [[item_bar_aether]], rèn [[pickaxe_aether]] (Power 115), [[staff_starlight]] và [[armor_vanguard]].
   - Đạt **100%** → Hạ Boss Hành Trình #5 [[boss_s5_abyssal_wyrm_ouroboros]] (rồng khoan đá 12 đốt), mở khóa Móc Câu Tinh Thể 3D!
3. **Thử Thách Sự Kiện Trung Cấp (Tùy chọn, Cấp 32–42)**:
   - Dùng Hương của [[npc_mira_alchemist]] hoặc đợi sự kiện tự nhiên để đánh [[boss_e3_sky_galleon_tempest]] (Không Tặc Bão Lốc) và [[boss_e4_mirage_sand_sphinx]] (Nhân Sư Cát Vàng) nhằm farm Giày Lướt Bão Cát & vũ khí tầm xa cực mạnh.
4. **Quyết Chiến Chúa Tể Hư Không Malakor (Cấp 36–44)**:
   - Bước vào [[dungeon_06_crimson_void_rift]] — farm [[item_ore_crimson]] và [[mob_raider]].
   - Chạm **100%** (hoặc dùng [[item_boss_idol]] tại [[station_altar]]) → Đánh bại Boss Hành Trình #6 [[boss_malakor]]!
   - Đoạt [[item_core_crimson]] để rèn đại kiếm huyền thoại [[sword_bloodmoon]] (sóng kiếm [[vfx_sword_wave]] xuyên phá).
5. **Nghi Thức Phá Vỡ Phong Ấn Địa Tâm (Cấp 45–50)**:
   - Nâng Max HP chạm trần Pre-Hardmode (`400 HP` bằng Trái Tim Pha Lê), chuẩn bị đủ [[item_potion_heal]] + thuốc buff từ [[npc_mira_alchemist]] + tẩy phụ trội tốt nhất tại [[npc_torin_blacksmith]].
   - Tiến vào [[dungeon_07_molten_underforge]] → Chạm **100%** để đối đầu Boss Gatekeeper #7 [[boss_s7_magma_bastion_vulcan]].
   - **Bước ngoặt toàn game**: Khi Vulcanus nổ tung, **Phong Ấn Địa Tâm vỡ nát**, bầu trời Thánh Địa bùng sáng dải ngân hà tím-vàng, quặng thần thoại mới xuất hiện và **[[mode_3_hardmode]] CHÍNH THỨC KÍCH HOẠT**!

## 3. Danh Sách Cổng Hầm Ngục & Boss Giai Đoạn 2
| Loại | Node Liên Kết | Vai Trò / Điều Kiện |
| --- | --- | --- |
| Cổng 4 | [[dungeon_04_spore_hive_caverns]] | Farm Bào Tử, giải cứu [[npc_mira_alchemist]] → Boss #4 |
| Cổng 5 | [[dungeon_05_aether_crystal_grotto]] | Farm [[item_crystal_aether]], [[mob_golem]] → Boss #5 |
| Cổng 6 | [[dungeon_06_crimson_void_rift]] | Farm [[item_ore_crimson]], [[mob_raider]] → Boss #6 |
| Cổng 7 | [[dungeon_07_molten_underforge]] | Farm Hỏa Tinh, hành lang dung nham → Boss #7 |
| **Boss Hành Trình #4** | [[boss_s4_vespera_matriarch]] | Bắt buộc (100% Cổng 4) |
| **Boss Hành Trình #5** | [[boss_s5_abyssal_wyrm_ouroboros]] | Bắt buộc (100% Cổng 5) |
| **Boss Hành Trình #6** | [[boss_malakor]] | Bắt buộc (100% Cổng 6 — Rớt [[item_core_crimson]] & [[sword_bloodmoon]]) |
| **Boss Hành Trình #7** | [[boss_s7_magma_bastion_vulcan]] | **Gatekeeper** (100% Cổng 7 — Mở [[mode_3_hardmode]]!) |
| *Boss Sự Kiện #3* | [[boss_e3_sky_galleon_tempest]] | Tùy chọn — Bão Gió Lốc Xâm Lăng |
| *Boss Sự Kiện #4* | [[boss_e4_mirage_sand_sphinx]] | Tùy chọn — Bão Cát Hoàng Hôn / Giải Đố Bia Cổ |

- Giai đoạn trước: [[mode_1_begin_journey]] · Giai đoạn tiếp theo: [[mode_3_hardmode]]
- Liên kết trung tâm: [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[sys_world_events_and_endgame]]
""",
        ),
        (
            "09-Campaign-Modes/mode_3_hardmode.md",
            {
                "id": "mode_3_hardmode",
                "entity_type": "campaign_mode",
                "name": "Giai Đoạn 3: Hard Mode — Thần Hoàng Sụp Đổ & Phá Đảo",
                "stage_order": 3,
                "level_range": "51–100+",
                "hp_range": "400 -> 600 HP",
                "gear_tier": "Tier 5 – Tier 8 (Tinh Hà / Thần Mộc / Vực Thẳm / Nhật Thực / Thiên Kiếm Aetherfall)",
                "story_boss_count": 5,
                "event_boss_count": 3,
                "tags": ["campaign", "hub", "mode/hardmode"],
            },
            """# Giai Đoạn 3: Hard Mode — Thần Hoàng Sụp Đổ & Phá Đảo (`mode_3_hardmode`)

> **Tầm nhìn trải nghiệm**: Thế giới lột xác hoàn toàn với độ khó tăng vọt, cơ chế bay lượn 3D (**Cánh Ánh Sao**), quặng thần thoại mới, 5 Hầm Ngục tầm cỡ sử thi, 3 Boss Sự Kiện đỉnh cao (gồm thử thách 1-hit Ban Ngày!) và trận quyết chiến phá đảo cùng **Đấng Kiến Tạo Vô Cực Aetherion**!

## 1. Biến Đổi Thế Giới Ngay Khi Vào Hard Mode
Ngay khoảnh khắc [[boss_s7_magma_bastion_vulcan]] gục ngã:
- **Mạch Quặng Thần Thoại** phun trào vào hệ thống cổng hầm ngục: `Cobalt Sao Băng` → `Mythril Ngọc Lục` → `Orichalcum Tinh Vân` → `Tinh Kim Aetherium`.
- Toàn bộ 7 Cổng Hầm Ngục cũ mở khóa **Tầng Ác Mộng (Nightmare Depth)** để farm Linh Hồn Ánh Sáng / Linh Hồn Bóng Tối.
- [[npc_torin_blacksmith]] mở khóa **Lò Rèn Thần Thoại** & Khảm Ngọc Huyền Thoại; [[npc_bobo_merchant]] và [[npc_mira_alchemist]] bán nguyên liệu chế **Cánh Ánh Sao (3D Wings)** giúp bay lượn, lơ lửng và đánh Boss không chiến!

## 2. Lộ Trình Cày Cuốc Từng Bước Đến Khi Phá Đảo (Cấp 51 → 100)
1. **Chế Cánh 3D & Chinh Phục Thành Cổ Cơ Giới (Cấp 51–62)**:
   - Bước vào [[dungeon_08_clockwork_citadel]] — cày quặng Cobalt/Mythril & Linh Hồn Cơ Giới để chế Cánh Ánh Sao + bộ giáp Tier 5.
   - Đạt **100%** → Đánh bại Boss Hành Trình #8 [[boss_s8_chrono_twins_castor_pollux]] (Song Tử Thời Không Băng-Lửa). Hạ xong làm thức tỉnh Rễ Cây Thế Giới!
2. **Rừng Rễ Thần Mộc & Nâng Max HP lên 600 (Cấp 62–74)**:
   - Tiến vào [[dungeon_09_overgrown_worldtree]] — thu **Quả Thần Mộc (Astral Lifefruits)** tăng vĩnh viễn từ `400 -> 600 HP` và quặng Lục Diệp.
   - Đạt **100%** → Hạ Boss Hành Trình #9 [[boss_s9_verdant_behemoth_sylvanus]], đoạt Chìa Khóa Đại Dương Đen & mở khóa Ngọc Độ Khó bậc cao tại [[npc_chronos_gatekeeper]].
3. **Thủy Chiến Đại Dương Đen & Săn Boss Sự Kiện Đỉnh Cao (Cấp 74–86)**:
   - Tiến vào [[dungeon_10_sunken_abyss_trench]] → Đạt **100%** và hạ Boss Hành Trình #10 [[boss_s10_leviathan_tidemaster]] giữa thủy triều dâng 3D.
   - *Tùy chọn cày đồ tối thượng trước trận cuối*:
     - Triệu hồi [[boss_e5_seraphina_prism_empress]] (đánh Ban Đêm để lấy Cánh Cầu Vồng, hoặc thử thách **Ban Ngày 1-Hit** để đoạt Thánh Kiếm Tự Hành!).
     - Vượt 15 Wave Đêm Hội Trăng Máu hạ [[boss_e6_pumpkin_dreadlord_samhain]] để săn Nhẫn Chí Mạng & Roi Linh Hồn.
4. **Thánh Điện Nhật Nguyệt & 4 Trụ Nguyên Tố (Cấp 86–95)**:
   - Tiến vào [[dungeon_11_solar_lunar_sanctum]] — phá hủy 4 Trụ Nguyên Tố Tinh Hà (tương ứng 4 nhánh build: Cận Chiến / Xạ Thủ / Pháp Sư / Triệu Hồi) để rèn **Bộ Giáp & Vũ Khí Tinh Hà Tier 7**.
   - Đạt **100%** → Hạ Boss Hành Trình #11 [[boss_s11_eclipse_archbishop_solaris]] (nhận diện phân thân qua bóng đổ 3D!). Cánh cổng **Ngai Vàng Vô Cực** chính thức mở trên bầu trời!
5. **TRẬN CHIẾN PHÁ ĐẢO — NGAI VÀNG VÔ CỰC (Cấp 95–100)**:
   - Bước qua [[dungeon_12_throne_of_eternity]] lên đấu trường kính sao ngoài tinh không.
   - Đối đầu **FINAL BOSS #12: [[boss_s12_aetherion_eternal_architect]]** (3 Giai Đoạn Sử Thi).
   - **PHÁ ĐẢO (GAME CLEAR!)**: Hạ gục Aetherion khôi phục vĩnh viễn Trụ Tinh Giới, phát nhạc vinh danh & Credits, tặng danh hiệu **Chúa Tể Tinh Giới**!
6. **Hậu Phá Đảo (Post-Game 100% Completion)**:
   - Hợp nhất các thanh kiếm xuyên suốt hành trình ([[sword_explorer]] + [[sword_rune]] + [[sword_bloodmoon]] + kiếm các Boss Hard Mode + Lõi Vô Cực Aetherion) để rèn **Thiên Kiếm Aetherfall** (tương đương Zenith của Terraria!).
   - Chinh phục **Tháp Vô Tận 100 Tầng** tại [[npc_chronos_gatekeeper]] và hạ Superboss ẩn [[boss_e7_omega_chronos_prime]]!

## 3. Danh Sách Cổng Hầm Ngục & Boss Giai Đoạn 3
| Loại | Node Liên Kết | Vai Trò / Điều Kiện |
| --- | --- | --- |
| Cổng 8 | [[dungeon_08_clockwork_citadel]] | Farm Cobalt/Mythril, chế Cánh 3D → Boss #8 |
| Cổng 9 | [[dungeon_09_overgrown_worldtree]] | Farm Quả Thần Mộc (600 HP) → Boss #9 |
| Cổng 10 | [[dungeon_10_sunken_abyss_trench]] | Thủy chiến 3D, San Hô Điện Quang → Boss #10 |
| Cổng 11 | [[dungeon_11_solar_lunar_sanctum]] | 4 Trụ Nguyên Tố Tinh Hà (Giáp Tier 7) → Boss #11 |
| Cổng 12 | [[dungeon_12_throne_of_eternity]] | Đấu trường kính sao tinh không → **Final Boss #12** |
| **Boss Hành Trình #8** | [[boss_s8_chrono_twins_castor_pollux]] | Bắt buộc (100% Cổng 8) |
| **Boss Hành Trình #9** | [[boss_s9_verdant_behemoth_sylvanus]] | Bắt buộc (100% Cổng 9) |
| **Boss Hành Trình #10** | [[boss_s10_leviathan_tidemaster]] | Bắt buộc (100% Cổng 10) |
| **Boss Hành Trình #11** | [[boss_s11_eclipse_archbishop_solaris]] | Bắt buộc (100% Cổng 11 — Mở Cổng Cuối) |
| **Boss Hành Trình #12** | [[boss_s12_aetherion_eternal_architect]] | **FINAL BOSS PHÁ ĐẢO** (100% Cổng 12!) |
| *Boss Sự Kiện #5* | [[boss_e5_seraphina_prism_empress]] | Tùy chọn — Đêm Đom Đóm / Thử Thách Ban Ngày 1-Hit |
| *Boss Sự Kiện #6* | [[boss_e6_pumpkin_dreadlord_samhain]] | Tùy chọn — Đêm Hội Trăng Máu 15 Wave |
| *Boss Sự Kiện #7* | [[boss_e7_omega_chronos_prime]] | Tùy chọn — Superboss Ẩn Tầng 100 Hậu Phá Đảo |

- Giai đoạn trước: [[mode_2_pre_hardmode]]
- Liên kết trung tâm: [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]] · [[sys_world_events_and_endgame]]
""",
        ),
    ]
    for path, fm, body in modes:
        _write_note(path, fm, body)


# ==============================================================================
# 2. 6 INTERACTIVE TOWN NPCs (vault/10-NPCs-and-Quests/)
# ==============================================================================
def build_npcs() -> None:
    npcs = [
        (
            "npc_elder_lumina",
            "Hiền Giả Lumina — Người Gác Đền Tinh Giới",
            "mode_1_begin_journey",
            None,
            "Cốt Truyện Chính, Hướng Dẫn Tiến Trình & Mở Khóa Ô Phụ Kiện",
            "Có sẵn ngay từ đầu tại Quảng Trường Thánh Địa (không cần nhà ở để xuất hiện, xây Thư Viện sẽ tăng +10% XP nhận được).",
            "Pháp sư cao tuổi áo choàng xanh lam ánh sao, gậy đồng hồ cát lơ lửng (`24-view` chuẩn đa góc nhìn).",
            """- **Chuỗi Nhiệm Vụ Cốt Truyện Chính (Main Story Questline)**: Dẫn dắt xuyên suốt 12 Boss Hành Trình từ [[mode_1_begin_journey]] → [[mode_2_pre_hardmode]] → [[mode_3_hardmode]].
- **Giải Mã Cổ Vật Boss**: Mỗi khi hạ Boss Hành Trình lần đầu, mang Mảnh Ấn về gặp Lumina để nhận **+1 Điểm Kỹ Năng** và mở khóa **Ô Phụ Kiện (Accessory Slot #4, #5, #6)** tại mốc Boss #3, #7, #10.
- **Tra Cứu Công Thức Nhanh**: Cho phép đặt bất kỳ nguyên liệu nào vào ô hỏi để xem toàn bộ công thức liên quan (kết nối trực tiếp với [[companion_gemini]] và Obsidian Knowledge Graph!).""",
            "Bình tĩnh, huyền bí, cập nhật lời thoại động theo từng Boss vừa hạ và thời tiết sự kiện.",
        ),
        (
            "npc_bobo_merchant",
            "Thương Nhân Chuột Túi Bobo — Tạp Hóa & Kho Báu",
            "mode_1_begin_journey",
            None,
            "Mua Bán Vật Phẩm, Nhu Yếu Phẩm, Rương Chứa Đồ & Thu Mua Chiến Lợi Phẩm",
            "Xuất hiện khi người chơi có ít nhất `500 Vàng` và dựng 1 căn nhà cơ bản tại Thánh Địa.",
            "Chuột túi mũm mĩm đeo ba lô đầy đèn lồng & túi tiền đồng leng keng, phong cách dễ thương đồng bộ với [[hero_purin]] và [[hero_chiikawa]] (`24-view`).",
            """- **Kho Hàng Mở Rộng Theo 3 Giai Đoạn**:
  - *Begin Journey*: [[item_torch]], [[item_potion_heal]], Bom Phá Đá, Đèn Lồng Thắt Lưng, Ống Heo Chứa Đồ (kho di động).
  - *Pre-Hard Mode*: Bình Máu Lớn, Đá Dịch Chuyển Về Thánh Địa (Recall Stone), Mũ Đèn Mỏ, Dây Cáp Móc Câu.
  - *Hard Mode*: Bình Máu Tinh Quang, Đá Khảm Lò Rèn, Nguyên Liệu Chế Cánh 3D & Hộp Khung Trưng Bày Cúp Boss.
- **Thu Mua Tự Động ("Bán Nhanh Rác")**: Một nút bấm bán toàn bộ đồ trùng thừa sau mỗi chuyến đi hầm ngục.""",
            "Vui tính, hóm hỉnh, giảm giá 15% khi đạt Độ Thân Thiết tối đa hoặc xây tiệm gần [[npc_torin_blacksmith]].",
        ),
        (
            "npc_torin_blacksmith",
            "Thợ Rèn Lùn Torin — Bậc Thầy Cường Hóa & Tẩy Phụ Trội",
            "mode_1_begin_journey",
            "dungeon_02_rusted_quarry",
            "Tẩy Phụ Trội Vũ Khí (Reforge Pity), Cường Hóa Trang Bị & Khảm Ngọc Rune",
            "Giải cứu khỏi lồng đá ở mốc **50% tiến độ** trong [[dungeon_02_rusted_quarry]], sau đó dựng Lò Rèn gần nhà để định cư.",
            "Chiến binh người lùn râu bện vòng đồng, tạp dề da chống cháy và búa rèn phát sáng than hồng (`24-view`).",
            """- **Tẩy Phụ Trội Vũ Khí & Phụ Kiện (Reforge — Lấy cảm hứng từ Goblin Tinkerer nhưng có Pity!)**:
  - Cuộn dòng thuộc tính: *Huyền Thoại (+15% DMG, +10% Speed, +5% Crit)*, *Thần Tốc*, *Kiên Cố (+4 DEF)*, *Hút Hồn*.
  - **Cơ chế Bảo Hiểm Pity**: Sau tối đa `8 lần` tẩy không ra phẩm chất Vàng/Huyền Thoại, lần thứ `9` chắc chắn cho chọn 1 trong 3 dòng đỉnh cao (loại bỏ cảm giác cháy túi ức chế!).
- **Cường Hóa (+1 → +10) & Khảm Ngọc Rune**: Gắn Ngọc Nguyên Tố farm từ Hầm Ngục vào [[sword_explorer]], [[sword_rune]], [[sword_bloodmoon]], [[staff_starlight]] và các vũ khí Hard Mode.
- **Bán Bản Vẽ Trạm Nâng Cao**: Đe Sắt, Lò Nung Thần Thoại (`mode_3_hardmode`), Bàn Hợp Nhất Phụ Kiện.""",
            "Cộc cằn nhưng nhiệt huyết, cực kỳ phấn khích khi người chơi mang [[item_core_crimson]] hoặc quặng Hard Mode về khoe.",
        ),
        (
            "npc_lyra_huntress",
            "Hội Trưởng Thợ Săn Lyra — Nhiệm Vụ Săn Quái & Bestiary",
            "mode_1_begin_journey",
            None,
            "Nhiệm Vụ Săn Tinh Anh Hàng Ngày, Sổ Tay Quái Vật (Bestiary) & Đổi Skin/Thú Cưỡi",
            "Xuất hiện sau khi người chơi hạ 20 quái bất kỳ hoặc vượt mốc 50% [[dungeon_01_emerald_grove]].",
            "Nữ cung thủ áo choàng xanh rêu, mắt diều hâu và ống tên tinh thể phát sáng (`24-view`).",
            """- **Bảng Nhiệm Vụ Săn Quái & Thử Thách Kỹ Năng (Bounty Board)**:
  - Nhiệm vụ farm XP nhanh: *"Hạ 25 [[mob_slime]]"*, *"Phá 5 mỏ [[node_ore_iron]]"*, *"Hạ [[boss_s1_prism_slime_emperor]] trong dưới 90 giây"*.
  - Phần thưởng: **Huy Chương Thợ Săn**, túi XP lớn, Chìa Khóa Rương Vàng Hầm Ngục.
- **Sổ Tay Bestiary**: Mở khóa tỷ lệ rớt đồ chính xác, điểm yếu nguyên tố của từng quái & Boss khi người chơi hạ đủ số lượng; đạt mốc `25% / 50% / 75% / 100%` Bestiary nhận buff vĩnh viễn `+3% ~ +12%` sát thương toàn diện!
- **Cửa Hàng Ngoại Hình & Thú Cưỡi**: Đổi Huy Chương lấy bùa hóa thân ([[skin_chiikawa]], [[skin_hachiware]], [[skin_usagi]], [[skin_purin]], [[skin_unicorn]]), thú cưng đi theo nhặt đồ và danh hiệu.""",
            "Sắc sảo, thực tế, luôn nhắc người chơi nâng cấp bình thuốc và né sóng xung kích trước khi vào Boss.",
        ),
        (
            "npc_mira_alchemist",
            "Phù Thủy Dược Thảo Mira — Giả Kim & Triệu Hồi Sự Kiện",
            "mode_2_pre_hardmode",
            "dungeon_04_spore_hive_caverns",
            "Điều Chế Thuốc Buff Chiến Đấu, Vườn Thảo Dược & Hương Triệu Hồi Boss Sự Kiện",
            "Giải cứu khỏi kén bào tử ở mốc **50% tiến độ** trong [[dungeon_04_spore_hive_caverns]].",
            "Phù thủy đội mũ nấm phát quang xanh ngọc, mang bình thủy tinh phát sáng bên hông (`24-view`).",
            """- **Xưởng Giả Kim Buff Boss**:
  - Chế hàng loạt thuốc buff kéo dài 5–8 phút: *Thuốc Da Sắt (+8 DEF)*, *Thuốc Tốc Hành (+20% Speed)*, *Thuốc Mắt Mỏ (phát sáng quặng xuyên đá)*, *Thuốc Hồi Sinh Linh Hồn*, *Thuốc Chí Mạng Tinh Quang*.
- **Hương Triệu Hồi Sự Kiện Chủ Động (Event Incense)**:
  - Không bắt người chơi chờ RNG mỏi mòn! Mira chế các loại Hương để kích hoạt ngay các sự kiện & **7 Boss Sự Kiện**:
    - *Hương Hoa Anh Đào* → [[boss_e1_sakura_stag_kami]]
    - *Nến Huyết Nguyệt* → [[boss_e2_bloodmoon_jester]]
    - *Cờ Hiệu Bão Tố* → [[boss_e3_sky_galleon_tempest]]
    - *Đồng Hồ Cát Cổ* → [[boss_e4_mirage_sand_sphinx]]
    - *Lồng Đèn Đom Đóm Khúc Xạ* → [[boss_e5_seraphina_prism_empress]]
    - *Bí Ngô Hắc Hỏa* → [[boss_e6_pumpkin_dreadlord_samhain]]""",
            "Mơ màng, mê nghiên cứu thảo dược và hay bình luận thú vị về ánh sáng bầu trời mỗi khi sự kiện nổ ra.",
        ),
        (
            "npc_chronos_gatekeeper",
            "Kiến Trúc Sư Không Gian Chronos — Quản Lý Cổng Hầm Ngục & Tháp Vô Tận",
            "mode_2_pre_hardmode",
            None,
            "Mở Khóa 12 Cổng Hầm Ngục, Khảm Ngọc Độ Khó Tăng Drop & Chủ Trì Tháp Vô Tận",
            "Thức tỉnh bên cạnh Trụ Tinh Giới ngay sau khi hạ [[boss_s3_warden_graveknight]] (chuyển sang [[mode_2_pre_hardmode]]).",
            "Thực thể mặc áo choàng tinh vân với vòng đồng hồ thiên văn xoay chậm sau lưng (`24-view`).",
            """- **Trạm Điều Phối 12 Cổng Hầm Ngục**: Cho phép người chơi dựng, sắp xếp và nâng cấp các **Cổng Hầm Ngục 3D** quanh Quảng Trường Thánh Địa, hoặc dịch chuyển tức thời tới tầng 50% đã mở khóa.
- **Ngọc Biến Đổi Hầm Ngục (Portal Modifiers — Risk vs Reward)**:
  - *Ngọc Hung Hãn*: Quái mạnh hơn +35% nhưng tăng **+50% XP & +40% tốc độ đầy Thanh Đồng Điệu**!
  - *Ngọc Kho Báu*: Tăng gấp đôi tỷ lệ rơi Quặng & Rương Hiếm.
  - *Ngọc Tái Đấu Boss*: Đi thẳng vào Đấu Trường Boss 100% để farm chiến lợi phẩm mà không cần chạy lại tầng 1–2.
- **Tháp Vô Tận 100 Tầng (Post-Game Boss Rush)**: Mở sau khi hạ [[boss_s12_aetherion_eternal_architect]], dẫn tới Superboss ẩn [[boss_e7_omega_chronos_prime]]!""",
            "Uy nghiêm, nói chuyện bằng thuật ngữ thời-không và ghi nhận mọi kỷ lục tốc độ hạ Boss của người chơi.",
        ),
    ]

    for nid, name, mode_id, rescued_in, role, unlock, visual, features, tone in npcs:
        fm: dict[str, Any] = {
            "id": nid,
            "entity_type": "npc",
            "name": name,
            "campaign_mode": mode_id,
            "role": role,
            "status": "planned",
            "tags": ["npc"],
        }
        if rescued_in:
            fm["rescued_in"] = rescued_in
        body = f"""# {name} (`{nid}`)

> **Vai trò**: {role}  
> **Giai đoạn xuất hiện**: [[{mode_id}]]  
> **Điều kiện mở khóa**: {unlock}

## Thiết Kế Hình Ảnh 2D3D (`24-view`)
- {visual}

## Tính Năng Tương Tác Chính
{features}

## Phong Cách Hội Thoại & Thân Thiết
- {tone}

- Liên kết: [[sys_npc_town_and_quests]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
"""
        _write_note(f"10-NPCs-and-Quests/{nid}.md", fm, body)


# ==============================================================================
# 3. 12 PROGRESSION-GATED DUNGEON PORTALS (vault/11-Dungeons-and-Portals/)
# ==============================================================================
def build_dungeons() -> None:
    dungeons = [
        (
            "dungeon_01_emerald_grove",
            "Cổng 1: Rừng Ngọc Lục Bảo Sương Mù",
            1,
            "mode_1_begin_journey",
            "boss_s1_prism_slime_emperor",
            "dungeon_02_rusted_quarry",
            "Mở sẵn ngay khi nhận nhiệm vụ đầu tiên từ [[npc_elder_lumina]].",
            "Rừng sồi cổ thụ xen hoa dại 3D phát sáng nhẹ trong sương sớm; đầm lầy gel lấp lánh và các mỏ đồng lộ thiên.",
            "[[mob_slime]], Slime Mầm Cây, Sói Rừng Sương Mù, Tinh Anh Slime Lăng Kính Nhỏ.",
            "[[item_wood]], [[item_gel]], [[item_ore_copper]], Thảo Dược Hồi Máu, Trái Tim Pha Lê (+20 HP).",
            "Mở điểm dịch chuyển Giữa Rừng + Rương Phụ Kiện chứa *Giày Chạy Nhanh Sơ Cấp*.",
            "Đấu Trường Bãi Cỏ Lăng Kính: Nơi triệu hồi [[boss_s1_prism_slime_emperor]].",
        ),
        (
            "dungeon_02_rusted_quarry",
            "Cổng 2: Hầm Mỏ Đá Rỉ Sét",
            2,
            "mode_1_begin_journey",
            "boss_s2_astral_watcher_oculus",
            "dungeon_03_whispering_catacombs",
            "Đánh bại [[boss_s1_prism_slime_emperor]] tại [[dungeon_01_emerald_grove]].",
            "Hệ thống hầm mỏ bậc thang 3D có đường ray xe goòng, giàn giáo gỗ, hốc đá phát sáng ánh đèn dầu và mạch sắt dày.",
            "Dơi Hầm Mỏ, Golem Đá Nhỏ, Bộ Xương Thợ Mỏ, Tinh Anh Mắt Nhỏ Lang Thang.",
            "[[item_stone]], [[item_ore_copper]], [[item_ore_iron]], Trái Tim Pha Lê, Phôi Rèn Sơ Cấp.",
            "**Giải cứu [[npc_torin_blacksmith]]** khỏi lồng sắt + Mở rương bản vẽ Đe Rèn!",
            "Đài Thiên Văn Ngầm Sụp Đổ: Nơi triệu hồi [[boss_s2_astral_watcher_oculus]].",
        ),
        (
            "dungeon_03_whispering_catacombs",
            "Cổng 3: Mộ Cổ Gió Hú",
            3,
            "mode_1_begin_journey",
            "boss_s3_warden_graveknight",
            "dungeon_04_spore_hive_caverns",
            "Đánh bại [[boss_s2_astral_watcher_oculus]] tại [[dungeon_02_rusted_quarry]].",
            "Hành lang mộ đá cẩm thạch tối màu, đèn ma trơi xanh lơ, bẫy gai trồi lên theo nhịp và phòng chứa cổ vật bị nguyền.",
            "Kỵ Sĩ Xương, Pháp Sư Hồn Ma, [[mob_raider]] (bản sơ cấp), Tinh Anh Hộ Vệ Chuông.",
            "[[item_lens]], [[item_brick]], Xương Cổ, Trái Tim Pha Lê, Móc Câu Sắt.",
            "Rương Cổ Vật chứa *Giày Lướt Đôi (Double Dash)* & công thức *Áo Choàng Bóng Đêm*.",
            "Sảnh Chuông Cổ 3D: Nơi đối đầu [[boss_s3_warden_graveknight]] để mở khóa [[mode_2_pre_hardmode]]!",
        ),
        (
            "dungeon_04_spore_hive_caverns",
            "Cổng 4: Động Tổ Ong Bào Tử Phát Quang",
            4,
            "mode_2_pre_hardmode",
            "boss_s4_vespera_matriarch",
            "dungeon_05_aether_crystal_grotto",
            "Vào [[mode_2_pre_hardmode]] & kích hoạt cổng tại [[npc_chronos_gatekeeper]].",
            "Hang động khổng lồ với các trụ nấm xanh phát sáng, tổ mật ong tinh thể treo lơ lửng và hồ mật vàng làm chậm bước chân.",
            "Ong Chiến Binh Pha Lê, Ếch Bào Tử Độc, Dây Leo Gai, Tinh Anh Ong Hộ Vệ Hoàng Gia.",
            "Mật Pha Lê, Bào Tử Phát Quang, Ngòi Độc, Thảo Dược Cao Cấp, Trái Tim Pha Lê.",
            "**Giải cứu [[npc_mira_alchemist]]** khỏi kén bào tử + mở khóa Xưởng Thuốc Buff & Hương Sự Kiện!",
            "Tổ Hoàng Gia Lục Giác: Nơi chiến đấu với [[boss_s4_vespera_matriarch]].",
        ),
        (
            "dungeon_05_aether_crystal_grotto",
            "Cổng 5: Động Tinh Thể Aether Ngầm",
            5,
            "mode_2_pre_hardmode",
            "boss_s5_abyssal_wyrm_ouroboros",
            "dungeon_06_crimson_void_rift",
            "Đánh bại [[boss_s4_vespera_matriarch]] và sở hữu [[pickaxe_iron]] (Power 70+).",
            "Hang pha lê xanh ngọc rực rỡ, các trụ gương phản xạ chùm sáng 3D và mạch [[node_crystal_aether]] lớn nhất Pre-Hardmode.",
            "[[mob_golem]], Tinh Linh Pha Lê Bắn Tia, Sâu Khoan Đá, Tinh Anh Khối Tinh Thể.",
            "[[item_crystal_aether]], [[item_ore_iron]], Lõi Gương, Mảnh Móc Câu Aether.",
            "Phòng Gương Cổ: Thưởng Móc Câu Tinh Thể 3D & 1 rương đầy [[item_crystal_aether]].",
            "Hố Xoáy Tinh Thể Khổng Lồ: Nơi [[boss_s5_abyssal_wyrm_ouroboros]] trồi lên xuyên mặt sàn 3D!",
        ),
        (
            "dungeon_06_crimson_void_rift",
            "Cổng 6: Khe Nứt Hắc Diện Huyết Tinh",
            6,
            "mode_2_pre_hardmode",
            "boss_malakor",
            "dungeon_07_molten_underforge",
            "Đánh bại [[boss_s5_abyssal_wyrm_ouroboros]] và rèn [[pickaxe_aether]] / [[armor_vanguard]].",
            "Vực đá hắc diện nứt đỏ rực dưới ánh Huyết Nguyệt, các bệ thờ cổ [[station_altar]] và dòng năng lượng hư không uốn lượn.",
            "[[mob_raider]], Ác Quỷ Hắc Diện, Mắt Hư Không, Tinh Anh Sứ Giả Huyết Nguyệt.",
            "[[item_ore_crimson]], [[item_lens]], [[item_gel]], [[item_boss_idol]] (mảnh ghép).",
            "Tế Đàn Huyết Tế: Giảm 25% sát thương Hư Không trong hầm ngục + Rương Thuốc Hồi Phục Cao Cấp.",
            "Đấu Trường Thánh Điện Huyết Nguyệt: Quyết chiến Boss 2D3D [[boss_malakor]]!",
        ),
        (
            "dungeon_07_molten_underforge",
            "Cổng 7: Lò Rèn Địa Tâm Nóng Chảy",
            7,
            "mode_2_pre_hardmode",
            "boss_s7_magma_bastion_vulcan",
            "dungeon_08_clockwork_citadel",
            "Đánh bại [[boss_malakor]] (khuyên dùng [[sword_bloodmoon]] hoặc [[staff_starlight]] & `400 HP`).",
            "Thành trì dung nham nằm trên cây cầu đá dài hàng trăm mét bắc qua biển magma 3D, thỉnh thoảng phun cột lửa báo trước.",
            "Quỷ Lửa Địa Tâm, Rắn Magma, Kỵ Sĩ Hỏa Thiết, Tinh Anh Lò Hơi Sống.",
            "Quặng Hỏa Tinh, Đá Hắc Diện, Bùa Chống Cháy, Phôi Nâng Cấp Khiên Hỏa Diệm.",
            "Trạm Cứu Hỏa Địa Tâm: Bùa Miễn Nhiễm Cháy Bỏng 10 phút + Cổng Dịch Chuyển thẳng tới Hành Lang Phong Ấn.",
            "Cây Cầu Phong Ấn Thế Giới: Trận chiến sống còn với [[boss_s7_magma_bastion_vulcan]] để mở [[mode_3_hardmode]]!",
        ),
        (
            "dungeon_08_clockwork_citadel",
            "Cổng 8: Thành Cổ Cơ Giới Tinh Hà",
            8,
            "mode_3_hardmode",
            "boss_s8_chrono_twins_castor_pollux",
            "dungeon_09_overgrown_worldtree",
            "Đã kích hoạt [[mode_3_hardmode]] (hạ [[boss_s7_magma_bastion_vulcan]]).",
            "Pháo đài bánh răng đồng-thép khổng lồ lơ lửng giữa tinh vân, sàn xoay cơ khí và các tia laser quét định kỳ.",
            "Hiệp Sĩ Dây Cót, Ụ Pháo Tinh Hà, Hồn Ma Cơ Khí, Tinh Anh Đồng Hồ Cát.",
            "Quặng Cobalt Sao Băng, Quặng Mythril Ngọc Lục, Linh Hồn Cơ Giới, Lông Vũ Ánh Sao (chế Cánh 3D!).",
            "Xưởng Dây Cót Hoàng Gia: Rương chứa **Bản Vẽ Cánh Ánh Sao (3D Wings)** & Linh Hồn Ánh Sáng.",
            "Mặt Đồng Hồ Thiên Văn Khổng Lồ: Đối đầu Song Tử [[boss_s8_chrono_twins_castor_pollux]].",
        ),
        (
            "dungeon_09_overgrown_worldtree",
            "Cổng 9: Rễ Cây Thế Giới Ngầm Yggdra",
            9,
            "mode_3_hardmode",
            "boss_s9_verdant_behemoth_sylvanus",
            "dungeon_10_sunken_abyss_trench",
            "Đánh bại [[boss_s8_chrono_twins_castor_pollux]] tại [[dungeon_08_clockwork_citadel]].",
            "Khu rừng ngầm rực rỡ ánh sáng sinh học, thân cây cổ thụ khổng lồ đan xen cầu rễ 3D và nụ hoa khổng lồ.",
            "Hoa Ăn Thịt Khổng Lồ, Rùa Giáp Lục Diệp, Ong Bắp Cày Thần Mộc, Tinh Anh Cổ Thụ.",
            "Quặng Lục Diệp (Chlorophyte-tier), **Quả Thần Mộc (Astral Lifefruits: 400 -> 600 HP)**, Tinh Chất Rừng Già.",
            "Suối Nguồn Sự Sống: Hồi đầy HP/Mana + khu vực mọc dày **Quả Thần Mộc** cho phép cày nhanh lên `600 HP`!",
            "Đấu Trường Bốn Cột Rễ Cổ: Trận chiến với [[boss_s9_verdant_behemoth_sylvanus]].",
        ),
        (
            "dungeon_10_sunken_abyss_trench",
            "Cổng 10: Vực Thẳm Đại Dương Đen",
            10,
            "mode_3_hardmode",
            "boss_s10_leviathan_tidemaster",
            "dungeon_11_solar_lunar_sanctum",
            "Đánh bại [[boss_s9_verdant_behemoth_sylvanus]] để nhận Chìa Khóa Đại Dương Đen.",
            "Tàn tích Atlantis chìm dưới màn nước phát sáng lam tím, cột san hô điện quang và các hòn đảo đá nổi dùng để không chiến.",
            "Chiến Binh Cá Mập Giáp Đồng, Sứa Điện Vực Thẳm, Ma Biển Sâu, Tinh Anh Kraken Nhỏ.",
            "San Hô Điện Quang, Ngọc Trai Vực Thẳm, Quặng Orichalcum Tinh Vân, Vảy Hải Long.",
            "Đền Thờ Bong Bóng Khí: Tặng Phụ Kiện *Hô Hấp & Bơi Lướt Biển Sâu* + mở đường xuống Rãnh Vực Thẳm.",
            "Bể Xoáy Vực Thẳm: Thủy chiến 3D với Hải Vương [[boss_s10_leviathan_tidemaster]].",
        ),
        (
            "dungeon_11_solar_lunar_sanctum",
            "Cổng 11: Thánh Điện Nhật Nguyệt Giao Hòa",
            11,
            "mode_3_hardmode",
            "boss_s11_eclipse_archbishop_solaris",
            "dungeon_12_throne_of_eternity",
            "Đánh bại [[boss_s10_leviathan_tidemaster]] tại [[dungeon_10_sunken_abyss_trench]].",
            "Thánh điện đá cẩm thạch vàng-đen chia làm 4 Sảnh Nguyên Tố Tinh Hà (Mặt Trời Cận Chiến / Bão Tố Xạ Thủ / Tinh Vân Pháp Sư / Tinh Thần Triệu Hồi).",
            "Tu Sĩ Nhật Thực, Vệ Binh 4 Trụ Tinh Hà, Kỵ Sĩ Sao Băng, Tinh Anh Hộ Trụ.",
            "4 Loại Mảnh Tinh Hà (rèn **Bộ Giáp & Vũ Khí Tinh Hà Tier 7** cho cả 4 nhánh build!), Tinh Kim Aetherium.",
            "Hoàn thành 2/4 Trụ Nguyên Tố mở Lò Rèn Tinh Hà tại chỗ để chế vũ khí Tier 7 ngay lập tức!",
            "Đỉnh Tháp Nhật Thực: Quyết đấu Đại Tư Tế [[boss_s11_eclipse_archbishop_solaris]] mở cổng Phá Đảo!",
        ),
        (
            "dungeon_12_throne_of_eternity",
            "Cổng 12: Ngai Vàng Vô Cực Ngoài Tinh Không",
            12,
            "mode_3_hardmode",
            "boss_s12_aetherion_eternal_architect",
            None,
            "Đánh bại [[boss_s11_eclipse_archbishop_solaris]] — Cánh cổng cuối cùng trên đỉnh Thánh Địa!",
            "Con đường kính sao lơ lửng giữa vũ trụ 3D, thiên thạch trôi chậm, các mảnh ký ức của 11 Boss trước xuất hiện dưới dạng ảo ảnh tinh quang.",
            "Tinh Thể Vệ Thần, Bóng Vang Hư Không, Sứ Giả Thiên Hà (lối dẫn ngắn giàu cảm xúc, tập trung dồn lực cho trận Boss cuối!).",
            "Bụi Sao Vô Cực, Tinh Hoa Nguyên Thủy, Bình Phục Hồi Vô Cực.",
            "Bệ Đá Hồi Ức: Nạp đầy 100% HP/Mana & lưu điểm hồi sinh ngay trước bậc thềm Ngai Vàng.",
            "Đấu Trường Kính Sao Vô Cực: **TRẬN CHIẾN PHÁ ĐẢO** với [[boss_s12_aetherion_eternal_architect]]!",
        ),
    ]

    for (
        did, name, order, mode_id, boss_id, next_d, unlock, biome, mobs, farm, mid50, arena100
    ) in dungeons:
        fm: dict[str, Any] = {
            "id": did,
            "entity_type": "dungeon",
            "name": name,
            "dungeon_order": order,
            "campaign_mode": mode_id,
            "story_boss": boss_id,
            "status": "planned",
            "tags": ["dungeon"],
        }
        if next_d:
            fm["unlocks_dungeon"] = next_d
        next_line = f"- Mở khóa cổng kế tiếp sau khi hạ Boss: [[{next_d}]]" if next_d else "- **Cổng Cuối Cùng**: Hoàn thành mở khóa chế độ **Hậu Phá Đảo & Tháp Vô Tận** tại [[npc_chronos_gatekeeper]]!"
        body = f"""# {name} (`{did}`)

> **Giai đoạn**: [[{mode_id}]] · **Thứ tự**: Cổng #{order}/12  
> **Điều kiện mở cổng**: {unlock}  
> **Boss Hành Trình trấn giữ**: [[{boss_id}]]

## 1. Bối Cảnh & Môi Trường 3D2D
- {biome}

## 2. Quái Vật & Tài Nguyên Farm
- **Quái thường & Tinh Anh**: {mobs}
- **Tài nguyên, Quặng & Vật phẩm farm**: {farm}

## 3. Cơ Chế Thanh Tiến Độ Hầm Ngục (`0% → 100%`)
- **0% – 49% (Tầng Nông & Farm XP)**: Hạ quái thường (`+2%–4%`), đào quặng/tinh thể (`+3%`), phá trụ/rương bị phong ấn (`+8%`).
- **Mốc 50% (Bước Ngoặt Giữa Hầm Ngục)**: {mid50}
- **51% – 99% (Tầng Tinh Anh)**: Săn Quái Tinh Anh (`+15%`) và vượt thử thách địa hình 3D để lấp đầy Thanh Đồng Điệu.
- **Mốc 100% (Khai Mở Tế Đàn Phong Ấn Boss)**: {arena100}

{next_line}
- Liên kết: [[sys_dungeon_portals_and_progress]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
"""
        _write_note(f"11-Dungeons-and-Portals/{did}.md", fm, body)


# ==============================================================================
# 4. ALL 19 BOSSES (12 STORY BOSSES incl. boss_malakor + 7 OPTIONAL EVENT BOSSES)
# ==============================================================================
def build_bosses() -> None:
    # 4A. Upgrade existing boss_malakor.md seamlessly into Story Boss #6 (preserving all GameData relations!)
    malakor_fm = {
        "id": "boss_malakor",
        "entity_type": "boss",
        "name": "Chúa Tể Hư Không Malakor",
        "boss_category": "story",
        "story_order": 6,
        "campaign_mode": "mode_2_pre_hardmode",
        "dungeon_portal": "dungeon_06_crimson_void_rift",
        "status": "implemented",
        "terraria_inspiration": "Boss Hắc Ám / Tiền Địa Tâm (thiết kế độc bản 8-dir 2D3D đã implement trong Godot 4.4)",
        "tags": ["boss", "boss/story"],
        "max_hp": 1000,
        "phase_2_hp": 500,
        "touch_damage_p1": 22,
        "touch_damage_p2": 28,
        "hit_radius": 1.65,
        "quad_size": [4.2, 4.2],
        "summon_item": "item_boss_idol",
        "uses_vfx": ["vfx_void_orb"],
        "drops": ["item_core_crimson", "item_bar_aether", "item_potion_heal", "sword_bloodmoon"],
        "code_refs": ["scripts/entities/boss_malakor.gd", "scripts/main_game.gd", "tools/bake_game_assets.py"],
    }
    malakor_body = """# Chúa Tể Hư Không Malakor (`boss_malakor`)

> **Vai trò trong kịch bản**: **Boss Hành Trình #6/12** — Thủ Lĩnh Khe Nứt Huyết Tinh ([[mode_2_pre_hardmode]])  
> **Cổng Hầm Ngục**: [[dungeon_06_crimson_void_rift]] · **Trạng thái**: Đã implement hoàn chỉnh 8 hướng 2D3D (`128×128`)!  
> **Triệu hồi**: Đạt 100% tiến độ [[dungeon_06_crimson_void_rift]], hoặc dùng [[item_boss_idol]] tại [[station_altar]] / phím `[B]`.

## Bộ Chiêu Thức 2 Giai Đoạn (1000 HP)
- **Phase 1 (100% → 50% HP)**: Đuổi 8 hướng, phóng 6 tia [[vfx_void_orb]], kẻ làn lao húc 3D trên mặt sàn và triệu hồi [[mob_raider]] áp sát.
- **Phase 2 (≤ 50% HP — Huyết Nguyệt Bùng Nổ)**: Bầu trời hóa đỏ rực, tung **Sóng Xung Kích Vòng Tròn 3D** (né bằng Nhảy hoặc [[skill_dash]]), bắn 10 tia [[vfx_void_orb]] hình quạt và lao húc 3 nhịp liên tiếp!

## Chiến Lợi Phẩm & Mở Khóa
- **Rớt trực tiếp**: [[item_core_crimson]] ×1, [[item_bar_aether]] ×6, [[item_potion_heal]] ×3, [[sword_bloodmoon]] ×1.
- **Mở khóa tiến trình**: Cho phép tiến vào [[dungeon_07_molten_underforge]] đối đầu Gatekeeper [[boss_s7_magma_bastion_vulcan]]!

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
"""
    _write_note("05-Enemies-and-Bosses/boss_malakor.md", malakor_fm, malakor_body)

    # 4B. 11 New Planned Story Bosses
    story_bosses = [
        (
            "boss_s1_prism_slime_emperor",
            "Hoàng Đế Slime Lăng Kính Gelora",
            1, "mode_1_begin_journey", "dungeon_01_emerald_grove", 450,
            "Lấy cảm hứng từ King Slime (Terraria) — sáng tạo thành khối địa chất ngọc lục bảo 6 mặt phản xạ ánh sáng 3D.",
            "Khối Slime ngọc lục bảo vát cạnh (`96×96` 2D3D) chứa vương miện pha lê lơ lửng bên trong; phát ánh sáng xanh lục phản xuống nền cỏ.",
            """- **Phase 1 (100% → 50%)**: Nhảy vọt lên không trung (tạo bóng tròn báo điểm rơi trên sàn 3D) rồi dậm mạnh sinh **Sóng Gel Vòng Tròn** phải nhảy qua; triệu hồi [[mob_slime]].
- **Phase 2 (≤ 50%)**: Mỗi mốc `50%` và `25%` HP, Gelora tách ra **2 Phân Thân Lăng Kính Nhỏ** đứng đối diện và bắn tia sáng khúc xạ nối thẳng qua đấu trường — người chơi lướt [[skill_dash]] xuyên khoảng trống để đập vỡ phân thân làm choáng Boss chính!""",
            ["Mảnh Ấn Khởi Nguyên #1", "Vương Miện Gelora (Phụ kiện tăng +25% tốc độ hồi phục & thân thiện Slime)", "Giày Bật Nhảy Lăng Kính", "12–18 Gel Tinh Thể + Quặng Đồng"],
            "Mở khóa [[dungeon_02_rusted_quarry]] và hoàn thành Chương 1 của [[npc_elder_lumina]].",
        ),
        (
            "boss_s2_astral_watcher_oculus",
            "Nhãn Tinh Canh Gác Orbis",
            2, "mode_1_begin_journey", "dungeon_02_rusted_quarry", 780,
            "Lấy cảm hứng từ Eye of Cthulhu (Terraria) — sáng tạo thành cỗ máy thiên văn cổ đại bằng đồng thau & con ngươi tinh vân tím.",
            "Quả cầu cơ học vỏ đồng khắc vòng sao bao bọc con ngươi pha lê tím khổng lồ (`96×96` 2D3D), xoay theo góc nhìn 3D.",
            """- **Phase 1 (100% → 55%)**: Bay lượn ở độ cao trung bình (tận dụng cơ chế đa góc nhìn nghiêng dưới!), thả 4 Vệ Tinh Mắt Nhỏ và bắn loạt tia sao chậm theo vòng tròn.
- **Phase 2 (≤ 55% — Vỏ Đồng Vỡ Tung)**: Lớp giáp đồng tách ra để lộ đồng tử tinh vân rực sáng, quét **Tia Laser Thiên Văn 270°** buộc người chơi chạy vòng theo chiều kim đồng hồ, sau đó lao húc 3 nhịp liên tiếp có đường kẻ đỏ cảnh báo!""",
            ["Mảnh Ấn Khởi Nguyên #2", "Khiên Lướt Orbis (Cho phép húc phản đòn khi nhấn Shift)", "Thấu Kính Tinh Vân (Nguyên liệu chế Cung & Trượng Tinh Giới)", "Thỏi Sắt + Mảnh Trái Tim Pha Lê"],
            "Mở khóa [[dungeon_03_whispering_catacombs]] và mở bán Đá Dịch Chuyển tại [[npc_bobo_merchant]].",
        ),
        (
            "boss_s3_warden_graveknight",
            "Hộ Mộ Cổ Kỵ Sĩ Ossian",
            3, "mode_1_begin_journey", "dungeon_03_whispering_catacombs", 1150,
            "Lấy cảm hứng từ Skeletron giữ cửa hầm ngục (Terraria) — sáng tạo thành Đại Kỵ Sĩ Giáp Đá Rêu Phong cầm Khiên Chuông Đồng & Lưỡi Hái Xích.",
            "Hiệp sĩ khổng lồ (`112×112` 2D3D) khoác giáp đá cổ nứt ánh lam, tay trái giữ Đại Khiên Chuông Đồng, tay phải vung Lưỡi Hái Xích.",
            """- **Phase 1 (100% → 50%)**: Luân phiên 2 thế: *Thế Khiên Chuông* (chặn 70% sát thương phía trước — người chơi phải lướt [[skill_dash]] ra sau lưng đánh vỡ khóa giáp!) và *Quét Lưỡi Hái Xích* tầm trung.
- **Phase 2 (≤ 50% — Tiếng Chuông Triệu Hồn)**: Ossian ném Khiên Chuông cắm xuống giữa sân tạo sóng âm đẩy lùi 3 nhịp, hóa cuồng xoay lưỡi hái thành cơn lốc 3D truy đuổi và triệu hồi hàng cột xương trồi lên theo đường thẳng.""",
            ["Mảnh Ấn Khởi Nguyên #3", "Chuông Hồn Cổ (Vũ khí Pháp Sư/Triệu Hồi bắn sóng âm xuyên giáp)", "Lưỡi Hái Xích Ossian (Vũ khí Cận Chiến tầm xa)", "Hồn Cốt Hắc Ám + Chìa Khóa Mộ Cổ"],
            "**Hoàn tất [[mode_1_begin_journey]]!** Đánh thức [[npc_chronos_gatekeeper]], nhận **Ô Phụ Kiện #4** từ [[npc_elder_lumina]] và mở cửa sang [[mode_2_pre_hardmode]]!",
        ),
        (
            "boss_s4_vespera_matriarch",
            "Nữ Hoàng Ong Pha Lê Vespera",
            4, "mode_2_pre_hardmode", "dungeon_04_spore_hive_caverns", 1650,
            "Lấy cảm hứng từ Queen Bee (Terraria) — sáng tạo thành Nữ Hoàng Ong Cánh Kính Màu điều khiển tổ mật & kim pha lê nảy tường.",
            "Ong chúa khổng lồ (`112×112` 2D3D) đôi cánh kính màu vàng-lục phát sáng selective HDR, vương miện mật ong.",
            """- **Phase 1 (100% → 50%)**: Lao ngang cực nhanh ở 3 tầng độ cao trên đấu trường 3D; bay cao thả 2 **Tổ Mật Hồi Máu** (nếu người chơi phá vỡ trước 5 giây sẽ được hồi +30 HP thay vì Boss hồi máu!).
- **Phase 2 (≤ 50% — Vũ Điệu Kim Pha Lê)**: Cánh kính phát sáng rực rỡ, bắn loạt kim pha lê nảy 1 lần trên vách đá đấu trường và gọi đàn ong nhỏ bay theo đường xoắn ốc.""",
            ["Mật Hoàng Gia (Tăng vĩnh viễn tốc độ hồi phục trong hầm ngục)", "Cung Kim Pha Lê Vespera (Vũ khí Xạ Thủ bắn 3 tia)", "Gậy Triệu Hồi Đàn Ong Kính (Vũ khí Triệu Hồi Sư)", "Tinh Chất Bào Tử Cao Cấp"],
            "Mở khóa [[dungeon_05_aether_crystal_grotto]] và nâng cấp kho thuốc Buff của [[npc_mira_alchemist]].",
        ),
        (
            "boss_s5_abyssal_wyrm_ouroboros",
            "Minh Xà Khoan Đá Ouroboros",
            5, "mode_2_pre_hardmode", "dungeon_05_aether_crystal_grotto", 2200,
            "Lấy cảm hứng từ Eater of Worlds (Terraria) — sáng tạo thành Rồng Đá Tinh Thể 12 đốt trồi sụp xuyên mặt đất 3D.",
            "Cơ thể phân đoạn 12 đốt bọc giáp đá hắc diện nạm gai [[item_crystal_aether]] phát sáng xanh lam, trườn theo đường cong Spline 3D.",
            """- **Phase 1 (100% → 45%)**: Lao xuyên từ lòng đất lên không trung tạo vòng cung khổng lồ rồi đâm xuống (điểm trồi lên phát vòng sáng cảnh báo 1.2 giây); nhả đá tinh thể nổ mảnh.
- **Phase 2 (≤ 45% — Bánh Xe Lửa Tách Đốt)**: Khi phá hủy giáp 4 đốt giữa, Ouroboros tách thành 2 đoạn độc lập: đoạn Đầu phun tia Aether quét mặt sân, đoạn Đuôi cuộn tròn thành bánh xe tinh thể lăn ép góc đấu trường!""",
            ["Khăn Choàng Vảy Rồng Đá (Giảm 15% sát thương nhận vào!)", "Thương Khoan Aether (Vũ khí Cận Chiến đâm liên hoàn)", "12–18 Tinh Thể Aether + Bản Vẽ Móc Câu 3D"],
            "Mở khóa [[dungeon_06_crimson_void_rift]] dẫn tới sào huyệt của [[boss_malakor]]!",
        ),
        (
            "boss_s7_magma_bastion_vulcan",
            "Thành Trì Dung Nham Sống Vulcanus",
            7, "mode_2_pre_hardmode", "dungeon_07_molten_underforge", 3600,
            "Lấy cảm hứng từ vai trò chốt chặn mở Hard Mode của Wall of Flesh (Terraria) — sáng tạo thành Pháo Đài Dung Nham Sống tiến ép trên Cầu Địa Tâm 3D.",
            "Cự tượng pháo đài khổng lồ (`144×144` 2D3D) rộng chắn ngang cầu đá, gồm **2 Tay Búa Đập Sàn + Lò Tim Hỏa Ngục** rực sáng ở chính giữa.",
            """- **Phase 1 (100% → 50%)**: Tiến chậm dọc hành lang Cầu Địa Tâm buộc người chơi vừa lùi vừa đánh; 2 Tay Búa luân phiên đập vỡ ô cầu tạo vùng nham thạch nóng (phải nhảy/lướt qua), mắt pháo đài bắn tia nhiệt đuổi chậm.
- **Phase 2 (≤ 50% — Mở Lò Tim Hỏa Ngục)**: Khi 2 Tay Búa bị phá hủy, cửa lò ở ngực mở toang lộ Trái Tim Địa Tâm! Vulcanus tăng tốc tiến ép, phun mưa cầu lửa 3D và hút luồng khí nóng đòi hỏi xả toàn lực [[sword_bloodmoon]] / [[staff_starlight]] để kết liễu trước khi hết cầu!""",
            ["Búa Phá Phong Ấn Vulcanus (Phá Mạch Quặng Thần Thoại Hard Mode!)", "Huy Hiệu 4 Nhánh Nghề (Tăng +15% DMG cho Cận Chiến / Xạ Thủ / Pháp Sư / Triệu Hồi)", "Lõi Địa Tâm Rực Cháy", "Rương Báu Khai Mở Hard Mode"],
            "**PHÁ VỠ PHONG ẤN THẾ GIỚI!** Chính thức kích hoạt **[[mode_3_hardmode]]**, mở khóa [[dungeon_08_clockwork_citadel]], nhận **Ô Phụ Kiện #5** từ [[npc_elder_lumina]] và giải phóng Quặng Thần Thoại!",
        ),
        (
            "boss_s8_chrono_twins_castor_pollux",
            "Song Tử Cơ Giới Thời Không Castor & Pollux",
            8, "mode_3_hardmode", "dungeon_08_clockwork_citadel", 5800,
            "Lấy cảm hứng từ The Twins / Bộ 3 Cơ Giới (Terraria) — sáng tạo thành cặp Thiên Thần Dây Cót Băng (Làm Chậm Thời Gian) & Lửa (Kiếm Nhiệt Siêu Tốc).",
            "2 thực thể 2D3D bay song hành (`96×96` mỗi con): **Castor** giáp bạc-lam cầm Đồng Hồ Băng, **Pollux** giáp vàng-đỏ cầm Song Kiếm Mặt Trời.",
            """- **Phase 1 (Cả 2 còn sống)**: Castor thả vùng cầu băng làm chậm tốc độ di chuyển trong bán kính 4m để tạo bẫy cho Pollux lao chém hình chữ X tốc độ cao; người chơi phải dùng **Cánh Ánh Sao (3D Wings)** bay vượt vùng băng.
- **Phase 2 (Hợp Nhất Dây Cót — khi 1 con bị hạ)**: Con còn sống hấp thụ lõi của đồng đội, tua ngược 2 giây vị trí cũ để né đòn và tung chuỗi đạn đồng hồ 12 hướng kết hợp lao húc rực lửa!""",
            ["Linh Hồn Thời Gian (Chế Cuốc/Giáp Mythril & Nâng Cấp Cánh 3D)", "Song Kiếm Nhị Nguyên (Kiếm thành phần cho Thiên Kiếm Aetherfall!)", "Đồng Hồ Dừng Nhịp (Phụ kiện làm chậm đạn địch khi sắp trúng đòn)", "Phôi Vũ Khí Cơ Giới Tier 5"],
            "Làm thức tỉnh Rễ Cây Thế Giới và mở khóa [[dungeon_09_overgrown_worldtree]]!",
        ),
        (
            "boss_s9_verdant_behemoth_sylvanus",
            "Cự Thú Rễ Thần Mộc Sylvanus",
            9, "mode_3_hardmode", "dungeon_09_overgrown_worldtree", 8200,
            "Lấy cảm hứng từ Plantera (Terraria) — sáng tạo thành Trái Tim Cổ Thụ Khổng Lồ bám dây leo vào 4 cột đá 3D trong rừng phát sáng.",
            "Bông hoa tinh thể cổ thụ khổng lồ (`128×128` 2D3D) có 4 xúc tu rễ cây neo vào 4 góc đấu trường, cánh hoa phát sáng xanh lục-hồng.",
            """- **Phase 1 (100% → 50%)**: Neo thân vào 4 cột đá, vung roi gai quét mặt sàn 3D và bắn hạt giống nảy 3 nhịp tạo đám mây bào tử độc; phá 1 dây leo giúp giảm tốc độ hồi máu của Boss.
- **Phase 2 (≤ 50% — Cuồng Nộ Bứt Rễ)**: Cánh hoa bung nở để lộ hàm răng gỗ tinh thể khổng lồ, bứt đứt toàn bộ dây leo để lao đuổi trực diện tốc độ cao kèm 6 chồi hoa nhỏ xoay quanh cắn phá!""",
            ["Chìa Khóa Đại Dương Đen (Mở khóa Cổng 10!)", "Trường Thương Thần Mộc (Vũ khí Cận Chiến phóng lá tinh thể)", "Sách Phép Rừng Già (Pháp Sư triệu hồi cột gai 3D)", "Hạt Giống Thú Cưỡi Cổ Thụ"],
            "Mở khóa [[dungeon_10_sunken_abyss_trench]] và mở Ngọc Độ Khó Ác Mộng tại [[npc_chronos_gatekeeper]].",
        ),
        (
            "boss_s10_leviathan_tidemaster",
            "Hải Vương Vực Thẳm Thalassor",
            10, "mode_3_hardmode", "dungeon_10_sunken_abyss_trench", 11500,
            "Lấy cảm hứng từ Duke Fishron + Golem (Terraria) — sáng tạo thành Thủy Long Giáp Đồng Atlantis điều khiển mực nước 3D dâng rút!",
            "Hải Long khổng lồ (`128×128` 2D3D) phủ vảy lam sẫm, giáp vai đồng Atlantis và bờm tia sét thủy triều.",
            """- **Phase 1 (100% → 55%)**: Triệu hồi **Vòi Rồng Xoáy Điện** đứng dọc mặt sân 3D và lao húc 3 nhịp liên hoàn góc hẹp.
- **Phase 2 (≤ 55% — Thủy Triều Dâng Ngập Sân)**: Mực nước điện quang dâng cao nhấn chìm mặt sàn thấp, buộc người chơi bay bằng **Cánh Ánh Sao** hoặc nhảy giữa 5 trụ đá Atlantis nổi để né những cú đớp tàng hình từ dưới mặt nước!""",
            ["Đinh Ba Sấm Biển (Vũ khí tầm trung gọi sét dây chuyền)", "Cánh Vây Hải Vương (Cánh 3D tốc độ bay & lướt nước đỉnh cao!)", "Bong Bóng Khiên Vực Thẳm (Phụ kiện hấp thụ 1 đòn chí tử mỗi 20 giây)", "Vảy Hải Long (Giáp Tier 6)"],
            "Nhận **Ô Phụ Kiện #6** từ [[npc_elder_lumina]] và mở khóa [[dungeon_11_solar_lunar_sanctum]]!",
        ),
        (
            "boss_s11_eclipse_archbishop_solaris",
            "Đại Tư Tế Nhật Thực Solaris",
            11, "mode_3_hardmode", "dungeon_11_solar_lunar_sanctum", 14800,
            "Lấy cảm hứng từ Lunatic Cultist (Terraria) — sáng tạo thành Pháp Sư Nhật Thực thử thách khả năng quan sát ánh sáng & bóng đổ 3D!",
            "Pháp sư áo choàng trắng-vàng-đen bay lơ lửng (`96×96` 2D3D) với vòng nhật thực quay quanh đầu và trượng thiên cầu.",
            """- **Phase 1 (100% → 45%)**: Dịch chuyển quanh đấu trường, bắn luân phiên Cầu Lửa Mặt Trời (nổ diện rộng), Băng Tinh Nhật Thực (đạn 6 hướng) và Tia Sét Dọc từ trời xuống.
- **Phase 2 (≤ 45% — Pháp Trận Phân Thân Bóng Đổ 3D!)**: Solaris vẽ Pháp Trận Tinh Đồ khổng lồ và tách làm **4 Bản Thể** — **chỉ bản thể THẬT có bóng đổ 3D chuẩn hướng mặt trời và vòng hào quang ngược chiều**! Đánh trúng bản thể thật sẽ phá vỡ nghi thức và làm choáng Boss 4 giây; đánh nhầm sẽ triệu hồi Rồng Nhật Thực nhỏ!""",
            ["Ấn Tinh Không Vô Cực (Chìa khóa mở Cổng Cuối #12!)", "Bàn Rèn Tinh Hà Cổ (Chế toàn bộ Bộ Giáp & Vũ Khí Tier 7 từ 4 Mảnh Tinh Hà)", "Gậy Nhật Thực (Vũ khí Pháp Sư bắn chùm quang học hội tụ)"],
            "Khai mở cánh cổng cuối cùng [[dungeon_12_throne_of_eternity]] dẫn tới **Trận Chiến Phá Đảo**!",
        ),
        (
            "boss_s12_aetherion_eternal_architect",
            "Vô Cực Tinh Thần Aetherion (FINAL BOSS — PHÁ ĐẢO)",
            12, "mode_3_hardmode", "dungeon_12_throne_of_eternity", 26000,
            "Lấy cảm hứng từ quy mô choáng ngợp của Moon Lord (Terraria) — sáng tạo độc bản thành Đấng Kiến Tạo Tinh Giới nửa thần giáp vàng trắng nửa tinh vân hư không.",
            "Thực thể thần thánh khổng lồ (`160×160` thân chính + 2 Bàn Tay Thần Khí độc lập) nổi lên sau rìa đấu trường kính sao, tỏa hào quang vàng-lam-tím 2D3D tuyệt đỉnh.",
            """- **Phase 1 (Phá Hủy 3 Ấn Thần Khí — 100% → 60%)**: Phải lần lượt phá hủy **Tay Trái (Kiếm Sao Chổi quét mặt sân)**, **Tay Phải (Lồng Giam Trọng Lực & đạn cầu tinh vân)** và **Con Mắt Tinh Hà Giữa Trán (Tia Quang Phổ Tử Thần quét 180° — né bằng bay vòng qua đỉnh đầu!)**.
- **Phase 2 (Mở Trái Tim Nguyên Thủy — 60% → 20%)**: Ba Ấn vỡ biến thành 3 Hồn Tinh Hà độc lập liên tục quấy rối, trong khi **Trái Tim Nguyên Thủy** ở ngực Aetherion mở ra nhận sát thương chính! Mặt sàn kính sao luân phiên nứt vỡ và tái tạo theo nhịp nhạc.
- **Phase 3 (Đại Hồng Thủy Tinh Quang — ≤ 20% HP)**: Nhạc chuyển cao trào giao hưởng 16-bit, Aetherion gom toàn bộ tinh vân kéo người chơi về tâm và tung **Vòng Xoáy Thiên Hà Đa Tầng** — đòi hỏi kết hợp nhuần nhuyễn Cánh 3D, [[skill_dash]] và toàn lực hỏa lực để tung đòn kết liễu **PHÁ ĐẢO**!""",
            ["Lõi Vô Cực Aetherion (Nguyên liệu tối thượng ghép Thiên Kiếm Aetherfall!)", "Vũ Khí Thần Khí Cuối cho 4 Nhánh (Kiếm Sao Băng / Súng Siêu Tân Tinh / Lăng Kính Vô Cực / Ấn Tinh Linh Tối Thượng)", "Cánh Kiến Tạo Vô Cực (Bay không giới hạn thời gian!)", "Danh Hiệu: Chúa Tể Tinh Giới & Chìa Khóa Tháp Vô Tận"],
            "**CHÍNH THỨC PHÁ ĐẢO GAME (CAMPAIGN CLEAR)!** Mở Credits Vinh Danh, mở công thức **Thiên Kiếm Aetherfall** và **Tháp Vô Tận 100 Tầng** tại [[npc_chronos_gatekeeper]]!",
        ),
    ]

    for (
        bid, name, order, mode_id, dungeon_id, hp, insp, visual, phases, loot, unlock
    ) in story_bosses:
        fm = {
            "id": bid,
            "entity_type": "boss",
            "name": name,
            "boss_category": "story",
            "story_order": order,
            "campaign_mode": mode_id,
            "dungeon_portal": dungeon_id,
            "status": "planned",
            "max_hp": hp,
            "terraria_inspiration": insp,
            "planned_loot": loot,
            "tags": ["boss", "boss/story"],
        }
        loot_md = "\n".join(f"- {x}" for x in loot)
        body = f"""# {name} (`{bid}`)

> **Phân loại**: **Boss Hành Trình Chính #{order}/12** (Bắt buộc trong mạch truyện)  
> **Giai đoạn**: [[{mode_id}]] · **Cổng Hầm Ngục**: [[{dungeon_id}]] · **HP dự kiến**: `{hp} HP`  
> **Nguồn cảm hứng & Sáng tạo độc bản**: {insp}

## 1. Hình Ảnh & Phong Cách 2D3D
- {visual}

## 2. Cơ Chế Chiến Đấu Theo Giai Đoạn
{phases}

## 3. Chiến Lợi Phẩm Đặc Trưng (Dự Kiến)
{loot_md}

## 4. Phần Thưởng Tiến Trình
- {unlock}

- Liên kết: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
"""
        _write_note(f"05-Enemies-and-Bosses/Story-Bosses/{bid}.md", fm, body)

    # 4C. 7 Optional Event Bosses (T = 2 + 2 + 3)
    event_bosses = [
        (
            "boss_e1_sakura_stag_kami",
            "Tinh Linh Hươu Anh Đào Hanami",
            1, "mode_1_begin_journey", 680,
            "Sự Kiện Đêm Đom Đóm / Mùa Hoa Anh Đào (tự nhiên hoặc đốt *Hương Hoa Anh Đào* tại [[npc_mira_alchemist]]).",
            "Lấy cảm hứng từ Boss Sinh Cảnh/Thời Tiết như Deerclops (Terraria) — sáng tạo theo mỹ học HD-2D thơ mộng với sừng pha lê anh đào.",
            """- **Phase 1**: Phi nước đại tạo vệt cánh hoa phát sáng trên cỏ 3D, gõ móng gọi 5 cột rễ hoa bật lên từ vị trí người chơi đứng 0.8 giây trước.
- **Phase 2 (≤ 45% — Bão Cánh Hoa Xoay Chiều)**: Tạo vòng bão cánh hoa xoay quanh đấu trường, đổi chiều đột ngột mỗi 4 giây — đánh thưởng sự linh hoạt!""",
            ["Cung Hoa Anh Đào (Bắn mũi tên tách thành 3 cánh hoa truy đuổi)", "Tù Và Lộc Thần (Thú cưỡi chạy nhanh + nhảy đôi cực đẹp)", "Cành Hoa Vĩnh Cửu (Trang trí Thánh Địa & tăng +10% tốc độ hồi máu gần đó)"],
        ),
        (
            "boss_e2_bloodmoon_jester",
            "Hề Rối Huyết Nguyệt Pierrot",
            2, "mode_1_begin_journey", 920,
            "Sự Kiện Đêm Huyết Nguyệt Sơ Cấp (10% mỗi đêm sau khi có `140 HP`, hoặc đốt *Nến Huyết Nguyệt* tại [[npc_mira_alchemist]]).",
            "Lấy cảm hứng từ Mini-Boss Đêm Huyết Nguyệt (Terraria) — sáng tạo thành Bậc Thầy Rối Bóng Đêm cầm lá bài ma thuật.",
            """- **Phase 1**: Nhảy lộn nhào ném quạt 5 lá bài huyết sắc nổ chậm trên mặt đất và kéo dây rối làm đổi hướng di chuyển tạm thời nếu trúng bùa.
- **Phase 2 (≤ 50% — Sân Khấu Ảo Ảnh)**: Tách làm 3 con rối cười vang (con thật có chuông mũ phát sáng đỏ!), liên tục dịch chuyển sau lưng người chơi.""",
            ["Áo Choàng Hút Máu Huyết Nguyệt (Hồi 4% sát thương gây ra!)", "Bộ Bài Ma Thuật (Vũ khí Pháp Sư/Xạ Thủ ném bài ngẫu nhiên hiệu ứng)", "Túi Ma Thuật (+10 ô hành trang vĩnh viễn)"],
        ),
        (
            "boss_e3_sky_galleon_tempest",
            "Chiến Hạm Không Tặc Bão Tố Skydrake",
            3, "mode_2_pre_hardmode", 2600,
            "Sự Kiện Bão Gió Lốc Xâm Lăng Thánh Địa (hoặc dùng *Cờ Hiệu Bão Tố* tại [[npc_mira_alchemist]]).",
            "Lấy cảm hứng từ Flying Dutchman / Pirate Invasion (Terraria) — sáng tạo thành Chiến Hạm Bay 3D thả neo câu xuống mặt sân.",
            """- **Phase 1**: Tàu bay lượn vòng ngoài rìa sân bắn đại bác bom hẹn giờ 3D (có thể đánh ngược bom bay trả lại thân tàu để gây sát thương chí mạng!) và thả lính không tặc.
- **Phase 2 (≤ 45% — Hạ Mỏ Neo Khổng Lồ)**: Thả mỏ neo nặng nề đập rung mặt sân 3D rồi tăng tốc quét gió lốc hất tung người chơi.""",
            ["Nỏ Đại Bác Liên Thanh (Vũ khí Xạ Thủ Pre-Hardmode siêu mạnh)", "La Bàn Kho Báu Hoàng Kim (Tăng +35% vàng & hiện rương ẩn)", "Mũ Thuyền Trưởng Không Tặc"],
        ),
        (
            "boss_e4_mirage_sand_sphinx",
            "Nhân Sư Ảo Ảnh Cát Vàng Aurea",
            4, "mode_2_pre_hardmode", 3100,
            "Sự Kiện Bão Cát Hoàng Hôn / Giải Đố Bia Cổ (hoặc dùng *Đồng Hồ Cát Cổ* tại [[npc_mira_alchemist]]).",
            "Ý tưởng hoàn toàn độc bản kết hợp Boss chiến đấu + giải đố nhanh ánh sáng 3D kiểu hầm mộ sa mạc!",
            """- **Phase 1**: Tạo bão cát thu hẹp tầm nhìn, triệu hồi cột cát xoáy di chuyển chậm và phóng lưỡi liềm cát 8 hướng.
- **Phase 2 (≤ 50% — Khiên Câu Đố Ánh Sáng)**: Aurea dựng Khiên Cát Bất Tử và thắp sáng thứ tự `3 Bia Cổ` quanh đấu trường — người chơi chạm đúng thứ tự trong 8 giây sẽ đập vỡ khiên & khiến Boss nhận gấp đôi sát thương!""",
            ["Giày Lướt Bão Cát (Tăng tốc chạy + lướt trên cát/nước)", "Pháp Khí Lốc Xoáy Sa Mạc (Vũ khí Pháp Sư gom quái cực đỉnh cho farm Hầm Ngục!)", "Bùa Miễn Nhiễm Làm Chậm"],
        ),
        (
            "boss_e5_seraphina_prism_empress",
            "Nữ Đế Khúc Xạ Cầu Vồng Seraphina",
            5, "mode_3_hardmode", 13500,
            "Sự Kiện Đêm Đom Đóm Tinh Quang (đốt *Lồng Đèn Đom Đóm Khúc Xạ* tại [[npc_mira_alchemist]] — có thể cố tình gọi vào **Ban Ngày** để mở Chế Độ Tử Thần!).",
            "Lấy cảm hứng từ Empress of Light (Terraria) — sáng tạo thành Thiên Thần Khúc Xạ 2D3D với vũ điệu đạn cầu vồng đồng bộ nhịp nhạc & thử thách Ban Ngày 1-Hit!",
            """- **Chế Độ Ban Đêm (Chuẩn)**: Vũ điệu đạn đạo cầu vồng có nhịp điệu cực đẹp mắt — tia lăng kính chéo hình sao, vòng giáo ánh sáng đuổi theo quỹ đạo cong, đòi hỏi bay lượn 3D mượt mà.
- **Chế Độ Giữa Trưa Nắng Gắt (Thử Thách Kỹ Năng Đỉnh Cao!)**: Mọi đòn đánh của Seraphina phát ánh sáng chói lòa gây **9999 sát thương (1-Hit KO!)** — nhưng nếu hạ gục hoàn hảo 100% sát thương vào Ban Ngày sẽ chắc chắn rớt **Thánh Kiếm Tinh Quang Tự Hành**!""",
            ["Thánh Kiếm Tinh Quang Tự Hành (100% rơi khi hạ vào Ban Ngày — vũ khí Triệu Hồi mạnh nhất game!)", "Cánh Khúc Xạ Cầu Vồng", "Nhạc Khúc Lăng Kính (Vũ khí Pháp Sư bắn cầu vồng xuyên mục tiêu)", "Vương Miện Ánh Sáng (Phụ kiện tăng độ sáng toàn màn hình)"],
        ),
        (
            "boss_e6_pumpkin_dreadlord_samhain",
            "Lãnh Chúa Bí Ngô Hắc Hỏa Samhain",
            6, "mode_3_hardmode", 12000,
            "Sự Kiện Đêm Hội Trăng Máu Mùa Thu 15 Wave (kích hoạt bằng *Bí Ngô Hắc Hỏa* tại [[npc_mira_alchemist]]).",
            "Lấy cảm hứng từ Pumpking & Pumpkin Moon (Terraria) — sáng tạo thành Kỵ Sĩ Không Đầu cưỡi chiến mã lửa xanh gặt linh hồn trên sân 3D.",
            """- **Cơ chế Sự Kiện 15 Wave**: Cày điểm hạ quái bí ngô & ma cây càng nhanh càng sớm chạm Wave 10–15 nơi Samhain xuất hiện liên tục (tỷ lệ rớt đồ tăng tới 100% ở Wave 15!).
- **Bộ Chiêu Thức**: Phi ngựa để lại tường lửa xanh, ném đầu bí ngô nảy nổ thành 8 tia lửa ma và vung lưỡi hái khổng lồ quét vòng cung 270°.""",
            ["Lưỡi Hái Hắc Hỏa (Thành phần quan trọng để ghép Thiên Kiếm Aetherfall!)", "Roi Linh Hồn Hắc Ám (Vũ khí Triệu Hồi Sư tăng tốc đánh đệ tử)", "Nhẫn Chí Mạng Tối Thượng (+15% Crit & +25% Crit DMG)", "Chiến Mã Lửa Xanh (Thú cưỡi siêu tốc)"],
        ),
        (
            "boss_e7_omega_chronos_prime",
            "Nguyên Mẫu Hư Không Omega-Zero (Superboss Ẩn Hậu Phá Đảo)",
            7, "mode_3_hardmode", 45000,
            "Sự Kiện Hậu Phá Đảo: Vượt qua Tầng 100 **Tháp Vô Tận (Boss Rush)** tại [[npc_chronos_gatekeeper]] sau khi đã hạ [[boss_s12_aetherion_eternal_architect]].",
            "Superboss ẩn hoàn toàn độc bản dành cho người chơi đã phá đảo và rèn xong *Thiên Kiếm Aetherfall*, lấy cảm hứng từ thử thách Boss Rush endgame.",
            """- **Phase 1 (Sao Chép Ký Ức Boss)**: Omega-Zero liên tục biến đổi tư thế mô phỏng các đòn biểu tượng của [[boss_malakor]], [[boss_s8_chrono_twins_castor_pollux]] và [[boss_e5_seraphina_prism_empress]] ở tốc độ +35%!
- **Phase 2 (Vùng Không Thời Gian Vỡ Vụn — ≤ 40%)**: Đảo chiều vòng xoay đạn đạo, giảm thời gian hồi [[skill_dash]] của người chơi xuống 0.35s để tạo nên màn đấu tốc độ ánh sáng nghẹt thở!""",
            ["Hào Quang Vĩnh Cửu (Hiệu ứng 2D3D thiên hà quanh nhân vật)", "Tượng Vàng Omega-Zero trưng bày Quảng Trường Thánh Địa", "Chứng Nhận 100% True Completion — Huyền Thoại Aetherfall"],
        ),
    ]

    for bid, name, order, mode_id, hp, trigger, insp, phases, loot in event_bosses:
        fm = {
            "id": bid,
            "entity_type": "boss",
            "name": name,
            "boss_category": "event",
            "event_order": order,
            "campaign_mode": mode_id,
            "status": "planned",
            "max_hp": hp,
            "terraria_inspiration": insp,
            "planned_summon": trigger,
            "planned_loot": loot,
            "tags": ["boss", "boss/event"],
        }
        loot_md = "\n".join(f"- {x}" for x in loot)
        body = f"""# {name} (`{bid}`)

> **Phân loại**: *Boss Sự Kiện / Tùy Chọn #{order}/7* (Không bắt buộc trong mạch truyện chính!)  
> **Giai đoạn đề xuất**: [[{mode_id}]] · **HP dự kiến**: `{hp} HP`  
> **Cách kích hoạt**: {trigger}  
> **Nguồn cảm hứng & Sáng tạo riêng**: {insp}

## 1. Cơ Chế Chiến Đấu & Điểm Độc Đáo
{phases}

## 2. Chiến Lợi Phẩm Độc Quyền (Lý Do Đáng Cày!)
{loot_md}

- Liên kết: [[sys_world_events_and_endgame]] · [[npc_mira_alchemist]] · [[03-Campaign-Master-Scenario]] · [[00-MOC-Gameplay-Graph]]
"""
        _write_note(f"05-Enemies-and-Bosses/Event-Bosses/{bid}.md", fm, body)


# ==============================================================================
# 5. 4 NEW PROGRESSION & ENDGAME SYSTEMS (vault/07-Systems/)
# ==============================================================================
def build_new_systems() -> None:
    systems = [
        (
            "sys_dungeon_portals_and_progress",
            "Hệ Thống Cổng Hầm Ngục, Thanh Đồng Điệu (0–100%) & Phong Ấn Boss",
            """# Hệ Thống Cổng Hầm Ngục, Thanh Đồng Điệu & Phong Ấn Boss (`sys_dungeon_portals_and_progress`)

> Kết nối hoàn hảo **Thánh Địa Khởi Nguyên** (nơi xây căn cứ, trưng bày, gặp NPC) với **12 Cổng Hầm Ngục 3D** chia theo 3 giai đoạn để cày XP, quặng và mở khóa Boss!

## 1. Vòng Lặp Trong Mỗi Cổng Hầm Ngục
1. **Bước qua Cổng 3D tại Thánh Địa**: Chọn 1 trong 12 cổng ([[dungeon_01_emerald_grove]] → [[dungeon_12_throne_of_eternity]]), có thể gắn thêm **Ngọc Biến Đổi Độ Khó** tại [[npc_chronos_gatekeeper]] để tăng Drop & XP.
2. **Thanh Tiến Độ Thanh Tẩy / Đồng Điệu (`0% → 100%`)**:
   - Hạ quái thường: `+2% ~ +4%` + điểm XP Tinh Hồn.
   - Khai thác mạch quặng / tinh thể hiếm: `+3%`.
   - Phá trụ phong ấn / giải bẫy phòng kho báu: `+8% ~ +10%`.
   - Hạ Quái Tinh Anh (Elite Mini-boss): `+15%`.
3. **Mốc 50% (Trạm Giữa Hầm Ngục)**:
   - Tự động mở **Điểm Dịch Chuyển Vĩnh Viễn (Shortcut Waypoint)** để các lần sau không phải chạy lại từ đầu.
   - Chứa rương phụ kiện hoặc **Lồng Giải Cứu NPC** ([[npc_torin_blacksmith]] ở Cổng 2, [[npc_mira_alchemist]] ở Cổng 4).
4. **Mốc 100% (Khai Mở Tế Đàn Phong Ấn Boss)**:
   - Tế Đàn ở cuối tầng 3 sáng rực! Người chơi chuẩn bị thuốc buff, bấm tương tác để bước vào **Đấu Trường Boss 3D**.
   - **Tái đấu tiện lợi**: Sau khi mở 100% một lần, người chơi có thể dùng Ấn Triệu Hồi (như [[item_boss_idol]]) hoặc **Ngọc Tái Đấu Boss** của [[npc_chronos_gatekeeper]] để farm Boss ngay lập tức!

- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_combat_and_physics]] · [[npc_chronos_gatekeeper]] · [[00-MOC-Gameplay-Graph]]
""",
        ),
        (
            "sys_npc_town_and_quests",
            "Hệ Thống Làng Thánh Địa, NPC Tương Tác, Cửa Hàng & Nhiệm Vụ",
            """# Hệ Thống Làng Thánh Địa, NPC Tương Tác, Cửa Hàng & Nhiệm Vụ (`sys_npc_town_and_quests`)

> Biến mặt phẳng Thánh Địa ([[sys_sandbox_dev]]) thành một thị trấn sống động nơi 6 NPC 2D3D (`24-view`) sinh sống, giao nhiệm vụ, bán đồ, rèn tẩy phụ trội và mở cổng hầm ngục!

## 1. Dàn 6 NPC Tương Tác + Đồng Hành AI
- [[npc_elder_lumina]] — Cốt truyện chính, giải mã Ấn Boss & thưởng **Ô Phụ Kiện**.
- [[npc_bobo_merchant]] — Tạp hóa, bình máu, bom, ống heo chứa đồ & nút bán nhanh đồ thừa.
- [[npc_torin_blacksmith]] — Cường hóa `+1..+10`, khảm Ngọc Rune & **Tẩy Phụ Trội có bảo hiểm Pity 9 lần**.
- [[npc_lyra_huntress]] — Bảng Nhiệm Vụ Săn Quái hàng ngày, Sổ Tay Bestiary (+12% DMG toàn diện) & đổi Skin ([[skin_chiikawa]], [[skin_hachiware]], [[skin_usagi]], [[skin_purin]], [[skin_unicorn]]).
- [[npc_mira_alchemist]] — Điều chế thuốc Buff & **Hương Triệu Hồi Sự Kiện** đánh 7 Boss Sự Kiện.
- [[npc_chronos_gatekeeper]] — Điều phối 12 Cổng Hầm Ngục, Ngọc Độ Khó & Tháp Vô Tận 100 Tầng.
- [[companion_gemini]] — Đồng hành AI bay theo hỗ trợ tra cứu công thức & điều khiển live (`[Tab]`).

## 2. Cơ Chế Nhà Ở & Độ Thân Thiết (Affection)
- Dựng nhà có tường ([[item_brick]]), bàn ([[item_workbench]]), ánh sáng ([[item_torch]]) giúp NPC dọn vào ở cố định.
- Hoàn thành nhiệm vụ & bố trí NPC cạnh người họ thích (vd: Bobo gần Torin, Mira gần vườn hoa) tăng **Độ Thân Thiết (Cấp 1–5)**: giảm giá mua/tẩy phụ trội tới `-20%` và mở khóa mặt hàng bí mật!

- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_crafting_and_inventory]] · [[00-MOC-Gameplay-Graph]]
""",
        ),
        (
            "sys_classes_leveling_and_accessories",
            "Hệ Thống 4 Nhánh Build, Cấp Độ Tinh Hồn & Phụ Kiện Cơ Động",
            """# Hệ Thống 4 Nhánh Build, Cấp Độ Tinh Hồn & Phụ Kiện Cơ Động (`sys_classes_leveling_and_accessories`)

> Tự do đổi lối chơi bất cứ lúc nào chỉ bằng cách đổi vũ khí & giáp (giống Terraria), kết hợp thanh Cấp Độ Tinh Hồn từ **Cấp 1 → 100** giúp mỗi chuyến farm Hầm Ngục đều có cảm giác mạnh lên rõ rệt!

## 1. 4 Nhánh Build Chiến Đấu Tự Do
| Nhánh Build | Vũ Khí Tiêu Biểu | Điểm Mạnh |
| --- | --- | --- |
| **Chiến Binh Cận Chiến (Vanguard)** | [[sword_explorer]] → [[sword_rune]] → [[sword_bloodmoon]] → *Thiên Kiếm Aetherfall* | Giáp dày ([[armor_vanguard]]), sóng kiếm [[vfx_sword_wave]], khiên phản đòn |
| **Xạ Thủ Tinh Giới (Ranger)** | Cung Đồng → Cung Hoa Anh Đào → Nỏ Đại Bác → Súng Siêu Tân Tinh | Tầm bắn xa an toàn, chí mạng cao, giữ khoảng cách với Boss |
| **Pháp Sư Tinh Quang (Arcanist)** | [[staff_starlight]] → Sách Rừng Già → Gậy Nhật Thực → Lăng Kính Vô Cực | Sát thương diện rộng, khống chế, bắn [[vfx_star_bolt]] & tia laser |
| **Triệu Hồi Sư Linh Thú (Summoner)** | Gậy Ong Kính → Roi Linh Hồn → *Thánh Kiếm Tinh Quang Tự Hành* | Triệu hồi linh thú 2D3D tự đánh Boss, tập trung toàn lực né đòn |

## 2. Lộ Trình Tăng Sức Mạnh Vĩnh Viễn
- **Cấp Độ Tinh Hồn (Lv 1 → 100)**: Farm XP trong 12 Hầm Ngục; mỗi cấp tăng nhẹ sát thương & mở điểm cộng 3 nhánh nội tại (*Sinh Tồn / Tấn Công / Cơ Động*).
- **Nâng Trần Máu (Max HP)**:
  - Khởi đầu: `100 HP`.
  - [[mode_1_begin_journey]] & [[mode_2_pre_hardmode]]: Nhặt **Trái Tim Pha Lê** (`+20 HP` mỗi viên, tối đa 15 viên → `400 HP`).
  - [[mode_3_hardmode]]: Thu hoạch **Quả Thần Mộc** trong [[dungeon_09_overgrown_worldtree]] (`+10 HP` mỗi quả, tối đa 20 quả → `600 HP`).
- **Lộ Trình Phụ Kiện Cơ Động (3 → 6 Ô Accessories)**:
  1. *Begin Journey*: Giày Chạy Nhanh → Giày Lướt Đôi → Khiên Lướt Phản Đòn.
  2. *Pre-Hard Mode*: Móc Câu Tinh Thể 3D → Giày Lướt Bão Cát → Khăn Choàng Giảm Sát Thương.
  3. *Hard Mode*: **Cánh Ánh Sao (3D Wings)** → Cánh Vây Hải Vương → **Cánh Kiến Tạo Vô Cực** (bay không giới hạn!).

- Liên kết: [[03-Campaign-Master-Scenario]] · [[sys_combat_and_physics]] · [[npc_torin_blacksmith]] · [[00-MOC-Gameplay-Graph]]
""",
        ),
        (
            "sys_world_events_and_endgame",
            "Hệ Thống Sự Kiện Thời Tiết, Chuyển Pha Hard Mode & Hậu Phá Đảo",
            """# Hệ Thống Sự Kiện Thời Tiết, Chuyển Pha Hard Mode & Hậu Phá Đảo (`sys_world_events_and_endgame`)

> Đảm bảo thế giới luôn sống động ngoài mạch truyện chính — với **7 Boss Sự Kiện tùy chọn**, khoảnh khắc chuyển pha Hard Mode bùng nổ và mục tiêu cày **100% True Completion** cực đã sau khi phá đảo!

## 1. Hệ Thống Sự Kiện Thế Giới & Thời Tiết Động
- Mỗi sự kiện có thể xảy ra tự nhiên theo chu kỳ ngày-đêm hoặc **chủ động triệu hồi bằng Hương** chế tại [[npc_mira_alchemist]]:
  - **Begin Journey (`T = 2`)**: *Mùa Hoa Anh Đào* ([[boss_e1_sakura_stag_kami]]), *Đêm Huyết Nguyệt Sơ Cấp* ([[boss_e2_bloodmoon_jester]]).
  - **Pre-Hard Mode (`T = 2`)**: *Bão Gió Lốc Không Tặc* ([[boss_e3_sky_galleon_tempest]]), *Bão Cát Ảo Ảnh* ([[boss_e4_mirage_sand_sphinx]]).
  - **Hard Mode (`T = 3`)**: *Đêm Đom Đóm Khúc Xạ / Thử Thách Ban Ngày 1-Hit* ([[boss_e5_seraphina_prism_empress]]), *Đêm Hội Trăng Máu 15 Wave* ([[boss_e6_pumpkin_dreadlord_samhain]]), *Tháp Vô Tận Tầng 100* ([[boss_e7_omega_chronos_prime]]).

## 2. Nghi Thức Phá Vỡ Phong Ấn (Pre-Hard Mode → Hard Mode)
- Khi [[boss_s7_magma_bastion_vulcan]] bị tiêu diệt tại [[dungeon_07_molten_underforge]], hệ thống lưu cờ `world_hardmode = true`:
  - Bầu trời Thánh Địa xuất hiện dải tinh vân mới, mở **Tầng Ác Mộng** cho 7 cổng cũ, giải phóng 4 tầng quặng Hard Mode và mở chuỗi Cổng 8–12 của [[mode_3_hardmode]].

## 3. Hậu Phá Đảo (Post-Game 100% Completion)
- Sau khi hạ Final Boss [[boss_s12_aetherion_eternal_architect]]:
  1. **Rèn Thiên Kiếm Aetherfall (Ultimate Zenith-tier Weapon)**: Hợp nhất di sản vũ khí suốt 3 giai đoạn — [[sword_explorer]] + [[sword_rune]] + [[sword_bloodmoon]] + *Song Kiếm Nhị Nguyên* + *Lưỡi Hái Hắc Hỏa* + *Kiếm Sao Băng* + *Lõi Vô Cực Aetherion*!
  2. **Tháp Vô Tận 100 Tầng (Boss Rush)** tại [[npc_chronos_gatekeeper]] → Chạm trán Superboss ẩn [[boss_e7_omega_chronos_prime]].
  3. **Sưu Tầm 100%**: Hoàn thành 100% Sổ Tay Bestiary ([[npc_lyra_huntress]]), thu thập đủ 19 Cúp Vàng Boss trưng bày Quảng Trường Thánh Địa và mở khóa toàn bộ Skin 24-View!

- Liên kết: [[03-Campaign-Master-Scenario]] · [[mode_2_pre_hardmode]] · [[mode_3_hardmode]] · [[00-MOC-Gameplay-Graph]]
""",
        ),
    ]
    for sid, name, body in systems:
        fm = {
            "id": sid,
            "entity_type": "system",
            "name": name,
            "status": "planned",
            "tags": ["system", "campaign"],
        }
        _write_note(f"07-Systems/{sid}.md", fm, body)


# ==============================================================================
# 6. MASTER CAMPAIGN HUB, UPDATED MOC & VISUAL OBSIDIAN CANVAS
# ==============================================================================
def build_master_hub_and_canvas() -> None:
    master_fm = {
        "id": "03-Campaign-Master-Scenario",
        "entity_type": "hub",
        "name": "Kịch Bản Toàn Tập: Cày Cuốc Từ Cấp 1 Đến Phá Đảo (3 Giai Đoạn)",
        "tags": ["hub", "campaign"],
    }
    master_body = """# Kịch Bản Toàn Tập: Aetherfall — Biên Niên Sử Tinh Giới (Cày Đến Khi Phá Đảo)

> **Bản thiết kế tổng thể (Master Game Design Blueprint)** cho toàn bộ quy trình chơi từ lúc tạo nhân vật **Cấp 1** tới khi hạ Final Boss **Phá Đảo (Cấp 100)** và chinh phục **Hậu Phá Đảo**, lưu trữ đồng bộ trong Obsidian Gameplay Knowledge Graph.  
> Xem bản đồ trực quan dạng bảng trắng tại: [[04-Campaign-Roadmap.canvas]]

---

## 1. Vòng Lặp Gameplay Cốt Lõi (Core Grind Loop)
```text
 [Thánh Địa Khởi Nguyên (Sanctuary Hub)]
   ├── Xây nhà, chế đồ (Workbench / Furnace / Altar), trưng bày Cúp Boss
   ├── Tương tác 6 NPC: Nhận nhiệm vụ · Mua đồ · Tẩy Phụ Trội · Chế Buff · Đổi Skin
   ▼
 [Bước Qua 1 Trong 12 Cổng Hầm Ngục 3D] (Gắn thêm Ngọc Độ Khó tăng Drop/XP)
   ├── Tầng 1–2 (0% → 49%): Farm Quái lấy XP, Đào Quặng, Nhặt Trái Tim / Quả Thần Mộc
   ├── Mốc 50%: Mở Điểm Dịch Chuyển + Rương Phụ Kiện / Giải Cứu NPC
   ├── Tầng 3 (51% → 99%): Săn Quái Tinh Anh & Vượt Thử Thách 3D
   ▼
 [Mốc 100% — Khai Mở Tế Đàn Phong Ấn] ──► Đánh BOSS HÀNH TRÌNH (N Boss / Giai đoạn)
   │                                              │
   ├── (Song Song — Tùy Chọn) ──► Sự Kiện Thời Tiết / Mặt Trăng ──► BOSS SỰ KIỆN (T Boss)
   ▼
 [Hạ Boss → Rớt Lõi/Vũ Khí Mới → Mở Cổng Kế Tiếp → Phá Phong Ấn Sang Giai Đoạn Mới → PHÁ ĐẢO!]
```

---

## 2. Tổng Quan 3 Giai Đoạn Phá Đảo (`12 Boss Hành Trình` + `7 Boss Sự Kiện` = `19 Boss`)

### 🌱 Giai Đoạn 1: [[mode_1_begin_journey]] (`Cấp 1–20` | `100 → 200 HP` | `N = 3`, `T = 2`)
- **Mục tiêu**: Xây căn cứ đầu tiên, cứu [[npc_torin_blacksmith]], thu hồi **3 Mảnh Ấn Khởi Nguyên** để đánh thức [[npc_chronos_gatekeeper]].
- **Cổng Hầm Ngục & Boss Hành Trình (`N = 3`)**:
  1. [[dungeon_01_emerald_grove]] → **#1 [[boss_s1_prism_slime_emperor]]** *(Cảm hứng King Slime — tách 3 lăng kính phản xạ tia sáng)*
  2. [[dungeon_02_rusted_quarry]] *(50%: cứu [[npc_torin_blacksmith]])* → **#2 [[boss_s2_astral_watcher_oculus]]** *(Cảm hứng Eye of Cthulhu — thiên cầu đồng & laser 270°)*
  3. [[dungeon_03_whispering_catacombs]] → **#3 [[boss_s3_warden_graveknight]]** *(Cảm hứng Skeletron — Khiên Chuông Đồng & Lưỡi Hái Xích; hạ xong mở Pre-Hard Mode!)*
- **Boss Sự Kiện Tùy Chọn (`T = 2`)**:
  - *#E1 [[boss_e1_sakura_stag_kami]]* (Mùa Hoa Anh Đào / Đêm Đom Đóm)
  - *#E2 [[boss_e2_bloodmoon_jester]]* (Đêm Huyết Nguyệt Sơ Cấp)

---

### 🔥 Giai Đoạn 2: [[mode_2_pre_hardmode]] (`Cấp 21–50` | `200 → 400 HP` | `N = 4`, `T = 2`)
- **Mục tiêu**: Giải cứu [[npc_mira_alchemist]], đào [[item_crystal_aether]], rèn [[pickaxe_aether]] / [[armor_vanguard]] / [[staff_starlight]], hạ [[boss_malakor]] lấy [[sword_bloodmoon]], rồi đánh sập **Thành Trì Dung Nham Sống** để phá vỡ Phong Ấn Thế Giới!
- **Cổng Hầm Ngục & Boss Hành Trình (`N = 4`)**:
  4. [[dungeon_04_spore_hive_caverns]] *(50%: cứu [[npc_mira_alchemist]])* → **#4 [[boss_s4_vespera_matriarch]]** *(Cảm hứng Queen Bee — cánh kính màu & tổ mật hồi máu)*
  5. [[dungeon_05_aether_crystal_grotto]] → **#5 [[boss_s5_abyssal_wyrm_ouroboros]]** *(Cảm hứng Eater of Worlds — rồng đá 12 đốt trồi sụp 3D)*
  6. [[dungeon_06_crimson_void_rift]] → **#6 [[boss_malakor]]** *(Đã implement! Boss Huyết Nguyệt rớt [[item_core_crimson]] & [[sword_bloodmoon]])*
  7. [[dungeon_07_molten_underforge]] → **#7 [[boss_s7_magma_bastion_vulcan]]** *(Gatekeeper kiểu Wall of Flesh bản pháo đài 3D — hạ xong KÍCH HOẠT HARD MODE!)*
- **Boss Sự Kiện Tùy Chọn (`T = 2`)**:
  - *#E3 [[boss_e3_sky_galleon_tempest]]* (Bão Gió Lốc Không Tặc)
  - *#E4 [[boss_e4_mirage_sand_sphinx]]* (Bão Cát Ảo Ảnh — giải đố 3 Bia Cổ phá khiên!)

---

### 🌌 Giai Đoạn 3: [[mode_3_hardmode]] (`Cấp 51–100+` | `400 → 600 HP` | `N = 5`, `T = 3`)
- **Mục tiêu**: Cày Quặng Thần Thoại, chế **Cánh Ánh Sao (3D Wings)**, thu **Quả Thần Mộc (600 HP)**, phá 4 Trụ Tinh Hà chế Giáp Tier 7 và đánh bại **Đấng Kiến Tạo Vô Cực Aetherion** để **PHÁ ĐẢO**!
- **Cổng Hầm Ngục & Boss Hành Trình (`N = 5`)**:
  8. [[dungeon_08_clockwork_citadel]] → **#8 [[boss_s8_chrono_twins_castor_pollux]]** *(Cảm hứng The Twins — Song Tử Dây Cót Băng-Lửa tua ngược thời gian)*
  9. [[dungeon_09_overgrown_worldtree]] → **#9 [[boss_s9_verdant_behemoth_sylvanus]]** *(Cảm hứng Plantera — Trái Tim Cổ Thụ bám 4 cột rễ 3D)*
  10. [[dungeon_10_sunken_abyss_trench]] → **#10 [[boss_s10_leviathan_tidemaster]]** *(Cảm hứng Duke Fishron — Hải Long điều khiển thủy triều dâng ngập sân)*
  11. [[dungeon_11_solar_lunar_sanctum]] → **#11 [[boss_s11_eclipse_archbishop_solaris]]** *(Cảm hứng Lunatic Cultist — phân thân nhận diện qua bóng đổ 3D)*
  12. [[dungeon_12_throne_of_eternity]] → **#12 [[boss_s12_aetherion_eternal_architect]]** *(FINAL BOSS PHÁ ĐẢO — 3 Giai Đoạn Sử Thi trên đấu trường kính sao!)*
- **Boss Sự Kiện & Hậu Phá Đảo (`T = 3`)**:
  - *#E5 [[boss_e5_seraphina_prism_empress]]* (Cảm hứng Empress of Light — có **Thử Thách Ban Ngày 1-Hit** thưởng Thánh Kiếm Tự Hành!)
  - *#E6 [[boss_e6_pumpkin_dreadlord_samhain]]* (Cảm hứng Pumpkin Moon — Đêm Hội Trăng Máu 15 Wave!)
  - *#E7 [[boss_e7_omega_chronos_prime]]* (Superboss Ẩn Tầng 100 **Tháp Vô Tận** sau khi đã rèn *Thiên Kiếm Aetherfall*!)

---

## 3. Dàn 6 NPC Tương Tác Tại Thánh Địa (+ Đồng Hành AI)
| NPC | Vai Trò Chính | Cách Mở Khóa |
| --- | --- | --- |
| [[npc_elder_lumina]] | Cốt truyện chính, giải mã Ấn Boss & mở Ô Phụ Kiện | Có sẵn đầu game |
| [[npc_bobo_merchant]] | Tạp hóa, bình thuốc, ống heo & bán nhanh đồ thừa | 500 Vàng + 1 nhà cơ bản |
| [[npc_lyra_huntress]] | Nhiệm vụ săn quái, Sổ Tay Bestiary & đổi Skin/Thú cưỡi | Hạ 20 quái / 50% Cổng 1 |
| [[npc_torin_blacksmith]] | Cường hóa, khảm Rune & Tẩy Phụ Trội có bảo hiểm Pity | Giải cứu ở 50% [[dungeon_02_rusted_quarry]] |
| [[npc_mira_alchemist]] | Thuốc Buff chiến đấu & Hương Triệu Hồi 7 Boss Sự Kiện | Giải cứu ở 50% [[dungeon_04_spore_hive_caverns]] |
| [[npc_chronos_gatekeeper]] | Quản lý 12 Cổng Hầm Ngục, Ngọc Độ Khó & Tháp Vô Tận | Hạ [[boss_s3_warden_graveknight]] |
| [[companion_gemini]] | Trợ lý AI bay theo hỗ trợ trực tiếp trong game (`[Tab]`) | Có sẵn đầu game |

---

## 4. Hệ Thống Cày Cuốc & Hậu Phá Đảo Bổ Sung
- [[sys_dungeon_portals_and_progress]] — Cổng Hầm Ngục 3 tầng, Thanh Đồng Điệu `0%–100%`, Ngọc Biến Đổi Độ Khó & Ấn Tái Đấu.
- [[sys_npc_town_and_quests]] — Thị trấn Thánh Địa, nhà ở NPC, Độ Thân Thiết & Nhiệm vụ Thợ Săn.
- [[sys_classes_leveling_and_accessories]] — 4 Nhánh Build (Cận Chiến / Xạ Thủ / Pháp Sư / Triệu Hồi), Cấp Tinh Hồn 1–100, nâng HP `100 → 400 → 600` & lộ trình Cánh 3D.
- [[sys_world_events_and_endgame]] — Sự kiện thời tiết, phá phong ấn Hard Mode, công thức rèn **Thiên Kiếm Aetherfall** và 100% True Completion!

- Liên kết trung tâm: [[00-MOC-Gameplay-Graph]] · [[01-Architecture-and-Sync-Spec]] · [[decisions-log]]
"""
    _write_note("00-Brain/03-Campaign-Master-Scenario.md", master_fm, master_body)

    # Native Obsidian JSON Canvas Whiteboard: 04-Campaign-Roadmap.canvas
    c_nodes = [
        # Top Hub & NPC Row
        {"id": "hub_master", "type": "file", "file": "00-Brain/03-Campaign-Master-Scenario.md", "x": 420, "y": -560, "width": 360, "height": 130, "color": "3"},
        {"id": "npc_grp", "type": "group", "label": "THÁNH ĐỊA KHỞI NGUYÊN — 6 NPC TƯƠNG TÁC", "x": -520, "y": -380, "width": 2240, "height": 170, "color": "5"},
        {"id": "n_lumina", "type": "file", "file": "10-NPCs-and-Quests/npc_elder_lumina.md", "x": -480, "y": -340, "width": 320, "height": 100, "color": "5"},
        {"id": "n_bobo", "type": "file", "file": "10-NPCs-and-Quests/npc_bobo_merchant.md", "x": -120, "y": -340, "width": 320, "height": 100, "color": "5"},
        {"id": "n_lyra", "type": "file", "file": "10-NPCs-and-Quests/npc_lyra_huntress.md", "x": 240, "y": -340, "width": 320, "height": 100, "color": "5"},
        {"id": "n_torin", "type": "file", "file": "10-NPCs-and-Quests/npc_torin_blacksmith.md", "x": 600, "y": -340, "width": 320, "height": 100, "color": "5"},
        {"id": "n_mira", "type": "file", "file": "10-NPCs-and-Quests/npc_mira_alchemist.md", "x": 960, "y": -340, "width": 320, "height": 100, "color": "5"},
        {"id": "n_chronos", "type": "file", "file": "10-NPCs-and-Quests/npc_chronos_gatekeeper.md", "x": 1320, "y": -340, "width": 340, "height": 100, "color": "5"},

        # Stage 1 Group: Begin Journey Mode
        {"id": "grp_m1", "type": "group", "label": "GIAI ĐOẠN 1: BEGIN JOURNEY MODE (Lv 1–20 | 3 Story + 2 Event)", "x": -520, "y": -140, "width": 660, "height": 980, "color": "4"},
        {"id": "m1", "type": "file", "file": "09-Campaign-Modes/mode_1_begin_journey.md", "x": -480, "y": -100, "width": 580, "height": 110, "color": "3"},
        {"id": "d1", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_01_emerald_grove.md", "x": -480, "y": 50, "width": 270, "height": 100, "color": "4"},
        {"id": "b1", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s1_prism_slime_emperor.md", "x": -170, "y": 50, "width": 270, "height": 100, "color": "1"},
        {"id": "d2", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_02_rusted_quarry.md", "x": -480, "y": 190, "width": 270, "height": 100, "color": "4"},
        {"id": "b2", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s2_astral_watcher_oculus.md", "x": -170, "y": 190, "width": 270, "height": 100, "color": "1"},
        {"id": "d3", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_03_whispering_catacombs.md", "x": -480, "y": 330, "width": 270, "height": 100, "color": "4"},
        {"id": "b3", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s3_warden_graveknight.md", "x": -170, "y": 330, "width": 270, "height": 100, "color": "1"},
        {"id": "e1", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e1_sakura_stag_kami.md", "x": -480, "y": 520, "width": 270, "height": 100, "color": "6"},
        {"id": "e2", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e2_bloodmoon_jester.md", "x": -170, "y": 520, "width": 270, "height": 100, "color": "6"},

        # Stage 2 Group: Pre-Hard Mode
        {"id": "grp_m2", "type": "group", "label": "GIAI ĐOẠN 2: PRE-HARD MODE (Lv 21–50 | 4 Story + 2 Event)", "x": 220, "y": -140, "width": 660, "height": 980, "color": "2"},
        {"id": "m2", "type": "file", "file": "09-Campaign-Modes/mode_2_pre_hardmode.md", "x": 260, "y": -100, "width": 580, "height": 110, "color": "3"},
        {"id": "d4", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_04_spore_hive_caverns.md", "x": 260, "y": 50, "width": 270, "height": 100, "color": "4"},
        {"id": "b4", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s4_vespera_matriarch.md", "x": 570, "y": 50, "width": 270, "height": 100, "color": "1"},
        {"id": "d5", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_05_aether_crystal_grotto.md", "x": 260, "y": 190, "width": 270, "height": 100, "color": "4"},
        {"id": "b5", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s5_abyssal_wyrm_ouroboros.md", "x": 570, "y": 190, "width": 270, "height": 100, "color": "1"},
        {"id": "d6", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_06_crimson_void_rift.md", "x": 260, "y": 330, "width": 270, "height": 100, "color": "4"},
        {"id": "b6", "type": "file", "file": "05-Enemies-and-Bosses/boss_malakor.md", "x": 570, "y": 330, "width": 270, "height": 100, "color": "1"},
        {"id": "d7", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_07_molten_underforge.md", "x": 260, "y": 470, "width": 270, "height": 100, "color": "4"},
        {"id": "b7", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s7_magma_bastion_vulcan.md", "x": 570, "y": 470, "width": 270, "height": 100, "color": "1"},
        {"id": "e3", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e3_sky_galleon_tempest.md", "x": 260, "y": 660, "width": 270, "height": 100, "color": "6"},
        {"id": "e4", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e4_mirage_sand_sphinx.md", "x": 570, "y": 660, "width": 270, "height": 100, "color": "6"},

        # Stage 3 Group: Hard Mode & Endgame
        {"id": "grp_m3", "type": "group", "label": "GIAI ĐOẠN 3: HARD MODE & PHÁ ĐẢO (Lv 51–100+ | 5 Story + 3 Event)", "x": 960, "y": -140, "width": 760, "height": 1120, "color": "6"},
        {"id": "m3", "type": "file", "file": "09-Campaign-Modes/mode_3_hardmode.md", "x": 1000, "y": -100, "width": 680, "height": 110, "color": "3"},
        {"id": "d8", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_08_clockwork_citadel.md", "x": 1000, "y": 50, "width": 310, "height": 100, "color": "4"},
        {"id": "b8", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s8_chrono_twins_castor_pollux.md", "x": 1360, "y": 50, "width": 320, "height": 100, "color": "1"},
        {"id": "d9", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_09_overgrown_worldtree.md", "x": 1000, "y": 190, "width": 310, "height": 100, "color": "4"},
        {"id": "b9", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s9_verdant_behemoth_sylvanus.md", "x": 1360, "y": 190, "width": 320, "height": 100, "color": "1"},
        {"id": "d10", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_10_sunken_abyss_trench.md", "x": 1000, "y": 330, "width": 310, "height": 100, "color": "4"},
        {"id": "b10", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s10_leviathan_tidemaster.md", "x": 1360, "y": 330, "width": 320, "height": 100, "color": "1"},
        {"id": "d11", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_11_solar_lunar_sanctum.md", "x": 1000, "y": 470, "width": 310, "height": 100, "color": "4"},
        {"id": "b11", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s11_eclipse_archbishop_solaris.md", "x": 1360, "y": 470, "width": 320, "height": 100, "color": "1"},
        {"id": "d12", "type": "file", "file": "11-Dungeons-and-Portals/dungeon_12_throne_of_eternity.md", "x": 1000, "y": 610, "width": 310, "height": 110, "color": "3"},
        {"id": "b12", "type": "file", "file": "05-Enemies-and-Bosses/Story-Bosses/boss_s12_aetherion_eternal_architect.md", "x": 1360, "y": 610, "width": 320, "height": 110, "color": "1"},
        {"id": "e5", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e5_seraphina_prism_empress.md", "x": 1000, "y": 800, "width": 215, "height": 110, "color": "6"},
        {"id": "e6", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e6_pumpkin_dreadlord_samhain.md", "x": 1230, "y": 800, "width": 215, "height": 110, "color": "6"},
        {"id": "e7", "type": "file", "file": "05-Enemies-and-Bosses/Event-Bosses/boss_e7_omega_chronos_prime.md", "x": 1460, "y": 800, "width": 220, "height": 110, "color": "6"},
    ]

    c_edges = [
        {"id": "ce_m12", "fromNode": "m1", "fromSide": "right", "toNode": "m2", "toSide": "left", "label": "Hạ Ossian -> Pre-Hard Mode"},
        {"id": "ce_m23", "fromNode": "m2", "fromSide": "right", "toNode": "m3", "toSide": "left", "label": "Phá Phong Ấn Vulcanus -> Hard Mode!"},
        {"id": "ce_d1b1", "fromNode": "d1", "fromSide": "right", "toNode": "b1", "toSide": "left", "label": "100%"},
        {"id": "ce_b1d2", "fromNode": "b1", "fromSide": "bottom", "toNode": "d2", "toSide": "top"},
        {"id": "ce_d2b2", "fromNode": "d2", "fromSide": "right", "toNode": "b2", "toSide": "left", "label": "100%"},
        {"id": "ce_b2d3", "fromNode": "b2", "fromSide": "bottom", "toNode": "d3", "toSide": "top"},
        {"id": "ce_d3b3", "fromNode": "d3", "fromSide": "right", "toNode": "b3", "toSide": "left", "label": "100%"},
        {"id": "ce_b3d4", "fromNode": "b3", "fromSide": "right", "toNode": "d4", "toSide": "left", "label": "Mở Pre-Hard Mode"},
        {"id": "ce_d4b4", "fromNode": "d4", "fromSide": "right", "toNode": "b4", "toSide": "left", "label": "100%"},
        {"id": "ce_b4d5", "fromNode": "b4", "fromSide": "bottom", "toNode": "d5", "toSide": "top"},
        {"id": "ce_d5b5", "fromNode": "d5", "fromSide": "right", "toNode": "b5", "toSide": "left", "label": "100%"},
        {"id": "ce_b5d6", "fromNode": "b5", "fromSide": "bottom", "toNode": "d6", "toSide": "top"},
        {"id": "ce_d6b6", "fromNode": "d6", "fromSide": "right", "toNode": "b6", "toSide": "left", "label": "100%"},
        {"id": "ce_b6d7", "fromNode": "b6", "fromSide": "bottom", "toNode": "d7", "toSide": "top"},
        {"id": "ce_d7b7", "fromNode": "d7", "fromSide": "right", "toNode": "b7", "toSide": "left", "label": "100%"},
        {"id": "ce_b7d8", "fromNode": "b7", "fromSide": "right", "toNode": "d8", "toSide": "left", "label": "PHÁ PHONG ẤN -> HARD MODE"},
        {"id": "ce_d8b8", "fromNode": "d8", "fromSide": "right", "toNode": "b8", "toSide": "left", "label": "100%"},
        {"id": "ce_b8d9", "fromNode": "b8", "fromSide": "bottom", "toNode": "d9", "toSide": "top"},
        {"id": "ce_d9b9", "fromNode": "d9", "fromSide": "right", "toNode": "b9", "toSide": "left", "label": "100%"},
        {"id": "ce_b9d10", "fromNode": "b9", "fromSide": "bottom", "toNode": "d10", "toSide": "top"},
        {"id": "ce_d10b10", "fromNode": "d10", "fromSide": "right", "toNode": "b10", "toSide": "left", "label": "100%"},
        {"id": "ce_b10d11", "fromNode": "b10", "fromSide": "bottom", "toNode": "d11", "toSide": "top"},
        {"id": "ce_d11b11", "fromNode": "d11", "fromSide": "right", "toNode": "b11", "toSide": "left", "label": "100%"},
        {"id": "ce_b11d12", "fromNode": "b11", "fromSide": "bottom", "toNode": "d12", "toSide": "top"},
        {"id": "ce_d12b12", "fromNode": "d12", "fromSide": "right", "toNode": "b12", "toSide": "left", "label": "PHÁ ĐẢO!"},
        {"id": "ce_b12e7", "fromNode": "b12", "fromSide": "bottom", "toNode": "e7", "toSide": "top", "label": "Hậu Phá Đảo"},
    ]
    _write_json("00-Brain/04-Campaign-Roadmap.canvas", {"nodes": c_nodes, "edges": c_edges})

    # Update 00-MOC-Gameplay-Graph.md cleanly with all new Campaign, Dungeon, NPC, Boss & System links!
    moc_fm = {
        "id": "00-MOC-Gameplay-Graph",
        "entity_type": "hub",
        "name": "Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D",
        "tags": ["hub"],
        "code_refs": ["scripts/core/game_data.gd", "tools/gameplay_kg_engine.py", "tools/obsidian_kg_mcp.py"],
    }
    moc_body = """# Bản Đồ Tri Thức Gameplay — Aetherfall: Terraria 3D2D

> **Nguồn Chân Lý Duy Nhất (Single Source of Truth)** cho toàn bộ thiết kế gameplay, kịch bản phá đảo 3 giai đoạn, cổng hầm ngục, NPC, items, công thức, nhân vật, quái/Boss và kỹ năng 2D3D.  
> Mọi cập nhật gameplay sau này đều truy vấn & cập nhật qua **Obsidian Graph** + **MCP `terraria3d-kg`** trước khi implement vào Godot 4.4.

## 1. Kiến Trúc, Kịch Bản & Đồng Bộ
- [[01-Architecture-and-Sync-Spec]] — Quy trình Graph-First, Quy tắc 24-View Đa Góc Nghiêng & lệnh sync
- [[03-Campaign-Master-Scenario]] — **Kịch Bản Toàn Tập: Cày Cuốc Từ Cấp 1 Đến Phá Đảo (3 Giai Đoạn)**
- [[04-Campaign-Roadmap.canvas]] — Sơ đồ Canvas Lộ Trình 3 Giai Đoạn, 12 Cổng Hầm Ngục, 19 Boss & 6 NPC
- [[02-Progression-Tree.canvas]] — Sơ đồ Canvas tiến trình chế tạo hiện tại
- [[decisions-log]] — Nhật ký mọi thay đổi gameplay

## 2. Kịch Bản 3 Giai Đoạn (Campaign Modes)
- [[mode_1_begin_journey]] (`Lv 1–20`: 3 Boss Hành Trình + 2 Boss Sự Kiện)
- [[mode_2_pre_hardmode]] (`Lv 21–50`: 4 Boss Hành Trình + 2 Boss Sự Kiện)
- [[mode_3_hardmode]] (`Lv 51–100+`: 5 Boss Hành Trình + 3 Boss Sự Kiện & Phá Đảo!)

## 3. Dàn 6 NPC Tương Tác & Nhân Vật 8 Hướng (24-View)
- **NPC Thánh Địa**: [[npc_elder_lumina]] · [[npc_bobo_merchant]] · [[npc_torin_blacksmith]] · [[npc_lyra_huntress]] · [[npc_mira_alchemist]] · [[npc_chronos_gatekeeper]]
- **Nhân vật chơi được & Đồng hành**: [[hero_unicorn]] · [[hero_purin]] · [[hero_chiikawa]] · [[hero_hachiware]] · [[hero_usagi]] · [[hero_wanderer]] · [[hero_vanguard]] · [[companion_gemini]]

## 4. 12 Cổng Hầm Ngục Viễn Chinh (0% → 100% Boss Seal)
- **Begin Journey**: [[dungeon_01_emerald_grove]] · [[dungeon_02_rusted_quarry]] · [[dungeon_03_whispering_catacombs]]
- **Pre-Hard Mode**: [[dungeon_04_spore_hive_caverns]] · [[dungeon_05_aether_crystal_grotto]] · [[dungeon_06_crimson_void_rift]] · [[dungeon_07_molten_underforge]]
- **Hard Mode**: [[dungeon_08_clockwork_citadel]] · [[dungeon_09_overgrown_worldtree]] · [[dungeon_10_sunken_abyss_trench]] · [[dungeon_11_solar_lunar_sanctum]] · [[dungeon_12_throne_of_eternity]]

## 5. Quái Vật & 19 Boss 2D3D (`12 Hành Trình` + `7 Sự Kiện`)
- **Quái thường hiện có**: [[mob_slime]] · [[mob_raider]] · [[mob_golem]]
- **Boss Hành Trình Mode 1**: [[boss_s1_prism_slime_emperor]] · [[boss_s2_astral_watcher_oculus]] · [[boss_s3_warden_graveknight]]
- **Boss Hành Trình Mode 2**: [[boss_s4_vespera_matriarch]] · [[boss_s5_abyssal_wyrm_ouroboros]] · [[boss_malakor]] · [[boss_s7_magma_bastion_vulcan]]
- **Boss Hành Trình Mode 3**: [[boss_s8_chrono_twins_castor_pollux]] · [[boss_s9_verdant_behemoth_sylvanus]] · [[boss_s10_leviathan_tidemaster]] · [[boss_s11_eclipse_archbishop_solaris]] · [[boss_s12_aetherion_eternal_architect]]
- **Boss Sự Kiện Tùy Chọn (`T = 2 + 2 + 3`)**: [[boss_e1_sakura_stag_kami]] · [[boss_e2_bloodmoon_jester]] · [[boss_e3_sky_galleon_tempest]] · [[boss_e4_mirage_sand_sphinx]] · [[boss_e5_seraphina_prism_empress]] · [[boss_e6_pumpkin_dreadlord_samhain]] · [[boss_e7_omega_chronos_prime]]

## 6. Tiến Trình Items & Vũ Khí Hiện Có (31 Items)
- **Khởi đầu (Tier 0)**: [[sword_explorer]] · [[pickaxe_copper]] · [[item_torch]] · [[item_wood]] · [[item_stone]] · [[skin_purin]] · [[skin_unicorn]] · [[skin_chiikawa]] · [[skin_hachiware]] · [[skin_usagi]]
- **Cơ bản (Tier 1)**: [[item_workbench]] · [[item_brick]] · [[item_potion_heal]] · [[item_gel]] · [[item_ore_copper]]
- **Sắt & Đồng (Tier 2)**: [[item_furnace]] · [[item_bar_copper]] · [[item_ore_iron]] · [[item_bar_iron]] · [[pickaxe_iron]] · [[sword_rune]] · [[armor_vanguard]] · [[item_lens]]
- **Aether & Triệu Hồi (Tier 3)**: [[item_crystal_aether]] · [[item_ore_crimson]] · [[item_bar_aether]] · [[pickaxe_aether]] · [[staff_starlight]] · [[item_boss_idol]]
- **Endgame Boss (Tier 4)**: [[item_core_crimson]] · [[sword_bloodmoon]]

## 7. Trạm Chế Tạo, Tài Nguyên & Kỹ Năng 2D3D
- **Trạm**: [[station_anywhere]] · [[station_workbench]] · [[station_furnace]] · [[station_altar]]
- **Mỏ & Cây**: [[node_tree_oak]] · [[node_tree_blossom]] · [[node_rock_stone]] · [[node_ore_copper]] · [[node_ore_iron]] · [[node_crystal_aether]] · [[node_ore_crimson]] · [[node_treasure_chest]]
- **Kỹ năng & VFX**: [[vfx_slash_arc]] · [[vfx_sword_wave]] · [[vfx_star_bolt]] · [[vfx_void_orb]] · [[skill_dash]]

## 8. Hệ Thống Cốt Lõi & Mở Rộng
- **Hiện có**: [[sys_combat_and_physics]] · [[sys_camera_3modes]] · [[sys_crafting_and_inventory]] · [[sys_sandbox_dev]] · [[sys_live_agent_studio]]
- **Kịch bản mở rộng**: [[sys_dungeon_portals_and_progress]] · [[sys_npc_town_and_quests]] · [[sys_classes_leveling_and_accessories]] · [[sys_world_events_and_endgame]]
"""
    _write_note("00-Brain/00-MOC-Gameplay-Graph.md", moc_fm, moc_body)

    # Append decision log entry
    log_path = VAULT_DIR / "08-Changelog-Decisions" / "decisions-log.md"
    if log_path.exists():
        now_s = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = (
            f"- **{now_s}** — Khởi tạo Kịch Bản Phá Đảo Toàn Tập [[03-Campaign-Master-Scenario]] & [[04-Campaign-Roadmap.canvas]]: "
            "3 giai đoạn ([[mode_1_begin_journey]], [[mode_2_pre_hardmode]], [[mode_3_hardmode]]), "
            "12 Cổng Hầm Ngục (`0%->100%`), 19 Boss 2D3D độc bản (12 Boss Hành Trình gồm [[boss_malakor]] + 7 Boss Sự Kiện), "
            "6 NPC tương tác và 4 hệ thống cày cuốc mở rộng.\n"
        )
        cur = log_path.read_text(encoding="utf-8")
        if "03-Campaign-Master-Scenario" not in cur:
            with log_path.open("a", encoding="utf-8") as lf:
                lf.write(entry)


def main() -> None:
    build_campaign_modes()
    build_npcs()
    build_dungeons()
    build_bosses()
    build_new_systems()
    build_master_hub_and_canvas()
    print("[Terraria3D KG] Generated complete 3-Stage Campaign Blueprint + Canvas in Obsidian vault!")


if __name__ == "__main__":
    main()
