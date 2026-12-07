---
id: sys_crafting_and_inventory
entity_type: system
name: Xưởng Trang Bị, Kho Đồ Trực Quan 3 Cột & Chế Tạo Theo Danh Mục
tags:
- system
- system/crafting
- system/ui
code_refs:
- scripts/core/game_data.gd
- scripts/entities/player_2d3d.gd
- scripts/ui/game_hud.gd
- scripts/main_game.gd
---

# Xưởng Trang Bị, Kho Đồ Trực Quan 3 Cột & Chế Tạo (`sys_crafting_and_inventory`)

## 1. Bố Cục Xưởng Trực Quan 3 Cột (`[C]` / `[I]`, `1176 × 676`)
- **Cột Trái (`308px`) — Nhân Vật 2D3D & 7 Ô Trang Bị**:
  - Chân dung Live 2D3D phóng to sắc nét (`FILTER_NEAREST`) kèm nút xoay 8 hướng `[◄] [►]`.
  - Lưới **7 Ô Trang Bị**: 3 Ô Giáp (`Mũ / Áo / Quần`), 3 Ô Phụ Kiện (`PK 1..3`) và 1 Ô Ngoại Hình (`Skin`) với hình chìm `ui_eq_*.png` khi trống; bấm vào ô để tháo trang bị về túi.
  - Bảng tổng hợp chỉ số trực tiếp (`HP`, `MP`, `DEF`, `DMG%`, `CRIT%`, `SPD%`, perks) + thẻ vàng **★ TRỌN BỘ (Set Bonus)** khi đủ 3 món cùng bộ.
- **Cột Giữa (`408px`) — Thanh Phím Tắt & Túi Đồ 30 Ô (`6×5`)**:
  - Hàng 9 ô Hotbar thu nhỏ đồng bộ trực tiếp với thanh công cụ, nút **[SẮP XẾP]** tự động gom loại vật phẩm.
  - Lưới **30 ô Túi Đồ** (`player.bag`, không trùng lặp với Hotbar): Chuột trái để xem chi tiết, Chuột phải để **Trang Bị / Gắn Hotbar nhanh**.
  - Khung **Chi Tiết Vật Phẩm Đang Chọn** với nút hành động theo ngữ cảnh (`[🛡 TRANG BỊ]`, `[🧪 DÙNG]`, `[✋ GẮN HOTBAR]`, `[📤 VỨT 1 [G]]`, `[📤 VỨT HẾT]`).
  - **Hệ Thống Vứt / Ném Vật Phẩm 3D (Drop Items)**:
    - Nhấn **`[G]`** để ném `1` vật phẩm đang cầm trên Hotbar (hoặc vật phẩm đang chọn khi mở `[C]/[I]`); nhấn **`Ctrl/Shift/Alt + [G]`** để ném trọn chồng (`stack`).
    - Hỗ trợ **Chuột giữa (`Middle-Click`)** hoặc **`Alt + Chuột trái`** trên bất kỳ ô Hotbar / Túi Đồ nào để vứt nhanh.
    - Vật phẩm người chơi vứt (`player_dropped`) bay theo vòng cung 3D ra phía trước, nảy nhẹ trên mặt đất, va chạm trụ/tường, hiển thị nhãn pixel `×N`, tự động gộp chồng cùng loại trên đất và có thời gian chờ `1.65s` + bán kính hút gọn `1.45m` để không bị tự hút ngược ngay lập tức (`scripts/entities/dropped_item.gd`).
- **Cột Phải (`412px`) — Xưởng Rèn & Công Thức Đồ Họa**:
  - Thanh trạng thái trạm chế tạo gần đó (`[✓ Tay]`, `[✓/✗ Bàn Chế Tạo]`, `[✓/✗ Lò Nung]`) và 5 Tab lọc danh mục (`Tất Cả`, `Vũ Khí/Cúp`, `Giáp & PK`, `Trạm/Bình`, `Thỏi`) + nút `[✓ Đủ Đồ]`.
  - Lưới icon công thức 6 cột phát viền vàng + dấu `✓` khi đủ nguyên liệu & trạm.
  - **Khung Chi Tiết Công Thức Trực Quan**: hiển thị icon lớn, thông số thành phẩm, thẻ nguyên liệu đồ họa (`icon 28×28` + số lượng `đang có / cần` tô xanh-đỏ) và nút lớn **[⚒ RÈN VẬT PHẨM]**.

## 2. Trạm Chế Tạo Liên Kết
- [[station_anywhere]] · [[station_workbench]] · [[station_furnace]] · [[station_altar]]

## Liên kết đồ thị
- Bản đồ tổng: [[00-MOC-Gameplay-Graph]]
- Hệ thống trang bị: [[sys_armor_and_equipment]] · [[sys_mana_and_arcane_regen]] · [[sys_combat_and_physics]]
