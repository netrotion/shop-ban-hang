---
id: 03-Campaign-Master-Scenario
entity_type: hub
name: 'Kịch Bản Toàn Tập: Cày Cuốc Từ Cấp 1 Đến Phá Đảo (3 Giai Đoạn)'
tags:
- hub
- campaign
---

# Kịch Bản Toàn Tập: Aetherfall — Biên Niên Sử Tinh Giới (Cày Đến Khi Phá Đảo)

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
