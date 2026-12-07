---
id: sys_npc_town_and_quests
entity_type: system
name: Hệ Thống Làng Thánh Địa, NPC Tương Tác, Cửa Hàng & Nhiệm Vụ
status: implemented
tags:
- system
- campaign
---

# Hệ Thống Làng Thánh Địa, NPC Tương Tác, Cửa Hàng & Nhiệm Vụ (`sys_npc_town_and_quests`)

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
