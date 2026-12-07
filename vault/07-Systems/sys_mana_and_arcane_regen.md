---
id: sys_mana_and_arcane_regen
entity_type: system
name: Hệ Thống Thanh Mana Tinh Quang & Hồi Năng Lượng (MP)
tags:
- system
- mana
code_refs:
- scripts/entities/player_2d3d.gd
- scripts/ui/game_hud.gd
- scripts/main_game.gd
- scripts/core/live_ai_director.gd
---

# Hệ Thống Thanh Mana Tinh Quang & Hồi Năng Lượng (`sys_mana_and_arcane_regen`)

> Thanh năng lượng **Aether Mana (`MP`)** kiểu Terraria-HD2D đặt ngay dưới thanh Máu trên HUD Pixel Low-Poly với viên sao tinh thể lam 8 cánh (`ui_mana_gem.png`), vạch crystal xanh lam (`ui_mana_fill.png`) và khung cảnh báo khi thiếu năng lượng (`ui_bar_frame_mana_warn.png`).

## 1. Chỉ Số & Quy Luật Hồi Mana Tự Động
- **Trần Mana mặc định**: `100 / 100 MP` (`Player2D3D.mana` / `max_mana`).
- **Tăng trần từ trang bị**: Mặc [[armor_vanguard]] tăng ngay `+40 MP` (lên `140 MP`) bên cạnh `+60 HP, +6 DEF`.
- **Trễ hồi sau khi tung chiêu (`mana_regen_delay`)**: `0.85 giây` (giống Terraria, ngắt hồi tức thời ngay sau khi xả phép).
- **Tốc độ hồi động theo trạng thái di chuyển**:
  - Đứng yên (`speed < 0.6 m/s`): **`+18.0 MP/giây`** (tập trung tụ khí nhanh).
  - Vừa di chuyển / né đòn: **`+9.5 MP/giây`**.
- **Hút Linh Hồn Cận Chiến (Soul Siphon)**: Đánh trúng quái hoặc Boss bằng đòn cận chiến hồi ngay **`+4 MP`**, khuyến khích lối đánh kết hợp kiếm - phép nhịp nhàng.
- **Chế độ Bất Tử (`god_mode`)**: Mana luôn đầy vô hạn (`★ VÔ HẠN`), không tiêu hao khi thi triển phép.

## 2. Tiêu Thụ Mana & Vật Phẩm Hồi Phục
- [[staff_starlight]] (*Trượng Tinh Quang* — bắn [[vfx_star_bolt]]): tiêu hao **`12 MP`** mỗi phát. Thiếu mana sẽ nhấp nháy khung đỏ-lam, phát âm thanh cảnh báo và hiện chữ nổi `"Thiếu Mana! (12 MP) [M]"`.
- [[sword_bloodmoon]] (*Huyết Nguyệt Đại Kiếm*): nhát chém cận chiến luôn **miễn phí (`0 MP`)**; phóng sóng kiếm xuyên phá [[vfx_sword_wave]] tiêu hao **`10 MP`** (khi dưới `10 MP`, nhân vật vẫn vung kiếm chém cận chiến bình thường mà không bị kẹt tay).
- [[item_potion_mana]] (*Bình Mana Tinh Quang*): hồi ngay **`+60 MP`** bằng phím tắt nhanh **`[M]`**, chuột phải/trái khi cầm trên tay (chế tạo tại [[station_workbench]] qua [[recipe_item_potion_mana]], đồng thời rớt từ [[node_treasure_chest]] và [[boss_malakor]]).

## Liên kết đồ thị (Knowledge Graph)
- [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]] · [[sys_classes_leveling_and_accessories]] · [[sys_crafting_and_inventory]]
