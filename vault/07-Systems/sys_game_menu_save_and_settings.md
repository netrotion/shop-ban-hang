---
id: sys_game_menu_save_and_settings
entity_type: system
name: Hệ Thống Menu Trò Chơi, Lưu Tiến Trình & Cài Đặt (Di Chuyển · Đồ Họa · Phím Tắt)
tags:
- system
- system/ui
- system/save
- system/settings
code_refs:
- scripts/core/game_settings.gd
- scripts/core/save_manager.gd
- scripts/ui/game_menu_modal.gd
- scripts/ui/game_hud.gd
- scripts/world/polygonal_grid_mesher.gd
- scripts/entities/player_2d3d.gd
- scripts/main_game.gd
---

# Hệ Thống Menu Trò Chơi, Lưu Tiến Trình & Cài Đặt (`sys_game_menu_save_and_settings`)

## 1. Menu Trò Chơi Hai Chế Độ (Title Screen & Pause Menu `[ESC]`)
- **Màn Hình Chính (Title Screen)**: Khi khởi động game ở chế độ thường (không phải `--capture-qa` hay Hot-Reload), game hiển thị `GameMenuModal` ở chế độ Title trên nền 3D HD-2D Quảng Trường Thánh Điện đang xoay camera nhẹ nhàng — ẩn HUD chiến đấu và cung cấp nút `Tiếp Tục Hành Trình`, `Hành Trình Mới`, `Lưu & Tải Tiến Trình`, `Tổ Đội Co-op & LAN [U]`, `Cài Đặt`, và `Thoát Trò Chơi`.
- **Menu Tạm Dừng (`[ESC]` hoặc nút `MENU [ESC]` trên HUD)**: Trong lúc chơi, nhấn `[ESC]` (khi không mở bảng phụ nào) sẽ mở `GameMenuModal` ở chế độ Tạm Dừng, đóng băng vòng lặp chiến đấu của quái, Boss & đạn, nhả khóa chuột tự động và cho phép lưu tiến trình hoặc chỉnh cài đặt tức thì.

## 2. Hệ Thống Lưu & Tải Tiến Trình (`SaveManager` — `user://saves/slot_1..3.json`)
- **3 Ô Lưu Độc Lập (`Ô Lưu 1..3`)**: Lưu đầy đủ:
  - Toàn bộ trạng thái nhân vật (`pos3`, `facing_yaw`, `HP/MP/DEF`, 7 ô trang bị giáp & phụ kiện, skin 24 góc nhìn, thanh phím tắt 9 ô, túi đồ 30 ô, bộ nhân tốc độ/sát thương).
  - Tiến độ chiến dịch (`bosses_slain`, `selected_boss_idx`, phúc lành NPC Thánh Địa, thời gian chơi `playtime_sec`, bầu trời `sky_preset`, góc nhìn & quy mô Tổ đội Co-op).
  - Công trình & Thế giới đã xây dựng: mọi trạm chế tạo 2D3D (`workbench`, `furnace`, `torch`), [[item_banner_frame]] kèm đường dẫn ảnh đã dán và góc xoay, mọi khối tường đa giác 3D (`PolygonalGridMesher.block_cells`) và vật phẩm rơi trên mặt đất (`drops`).
- **Lưu Nhanh `[F5]` · Nạp Nhanh `[F9]` · Tự Động Lưu (Auto-Save)**: Tự động lưu mỗi `180s` khi đang chơi và ngay sau khi hạ gục Boss (có thể bật/tắt trong tab Lưu Tiến Trình).

## 3. Cài Đặt Di Chuyển, Đồ Họa Forward+ & Phím Tắt Cơ Bản (`GameSettings` — `user://game_settings.json`)
- **Cài Đặt Di Chuyển & Camera**: Độ nhạy chuột (`30%–250%`), Đảo trục dọc chuột (`Invert Y`), Tốc độ xoay camera `[Q/E]` (`50%–200%`), Chế độ Chạy hành trình (`Chuẩn 100%` / `Tự Chạy Nhanh +22%`), Tự bước/nhảy bậc thềm 1 khối (`Auto-Jump`), Giữ phím nhảy để nhảy liên tục (`Hold-to-Jump`), Độ rung Camera & nhịp bước chân (`0% / 50% / 100%`).
- **Cài Đặt Đồ Họa Forward+ & Âm Thanh**: 4 cấu hình nhanh (`Thấp`, `Trung Bình`, `Cao — Chuẩn HD-2D`, `Tối Đa`), Chế độ cửa sổ (`Cửa Sổ` / `Toàn Màn Hình`), VSync, Giới hạn FPS (`Tự Do / 60 / 120 / 144`), Khử răng cưa 3D MSAA (`Tắt / 2× / 4× / 8×`), Đổ bóng mặt trời 3D (`Tắt / Nhẹ / Sắc Nét`), SSAO, HDR Bloom (`glow_hdr_threshold = 1.02`), Mật độ hoa cỏ 3D (`0% / 50% / 100%`), Bật/tắt âm thanh & Âm lượng nhạc nền BGM (`0%–100%`).
- **Cài Đặt Phím Tắt Cơ Bản (14 Hành Động — Click-to-Rebind)**: Cho phép đổi trực tiếp 14 phím điều khiển cốt lõi (`W/S/A/D`, `SPACE`, `SHIFT`, `Q/E`, `V`, `C`, `F`, `G`, `H`, `M`) với cơ chế tự động hoán đổi khi trùng phím và nút Khôi Phục Mặc Định 1 chạm.

## Liên kết đồ thị
- Bản đồ tổng: [[00-MOC-Gameplay-Graph]]
- Hệ thống liên quan: [[sys_camera_3modes]] · [[sys_combat_and_physics]] · [[sys_crafting_and_inventory]] · [[sys_polygonal_world_blocks]] · [[sys_multiplayer_and_coop_raid]]
