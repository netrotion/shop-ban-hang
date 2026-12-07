---
description: Mandatory Strict Rule-Driven Polygonal World Connectivity Standard (16-State Dual-Grid Ground Autotiling + 8-Neighbor 3D Chamfered Polygonal Block Meshing) for Terraria 3D2D.
---

# Quy Tắc Liên Kết Khối Đa Giác Chặt Chẽ (Strict Polygonal World Connectivity)

Mọi địa hình, quảng trường, lối đi, bậc thềm, vách đá, tường thành và hầm ngục 3D2D trong **Aetherfall: Terraria 3D2D** phải giữ nguyên đồ họa Pixel-PBR hiện tại (`32 texels/m`, `FILTER_NEAREST`, normal map 3D, bảng màu 6 sắc độ) nhưng **KHÔNG ĐƯỢC bố trí theo các khối hình hộp `90°` cứng ngắc**. Thay vào đó, mọi khối vuông trên lưới nguyên đều biến đổi thành **hình khối đa giác khít mạch** theo 3 quy luật toán học bắt buộc:

## 1. Quy Luật Dual-Grid 16 Trạng Thái cho Mặt Phẳng (Ground Transitions)
- Lưới logic `ground_cells[gx, gz]` vẫn là lưới nguyên `1m × 1m` chặt chẽ, nhưng lưới vẽ trực quan dịch `+0.5m` theo cả `X` và `Z` sao cho 4 góc `(NW, NE, SE, SW)` của mỗi ô vẽ khớp đúng tâm 4 ô logic lân cận.
- Tính mặt nạ 4-bit `mask = NW*8 + NE*4 + SE*2 + SW*1` (`0..15`) ánh xạ vào `assets/tiles/poly_ground_atlas_{albedo,normal}.png` (`4×5` ô padded `48×48`, vùng trong `32×32`):
  - **Góc lồi (`1, 2, 4, 8`)**: Cắt vát `45°` qua đúng trung điểm cạnh (`15.5px`), biến khối `1×1` thành hình thoi/bát giác, biến hình vuông `N×M` thành đa giác 8 cạnh khít mạch.
  - **Cạnh thẳng (`3, 6, 9, 12`)**: Đá bó vỉa đa giác vát mép 3D kèm răng cỏ giao thoa tự nhiên; 2 đầu mép luôn khóa chặt tại `15.5px` để không bao giờ lệch đường nối.
  - **Góc lõm (`7, 11, 13, 14`)**: Vát góc trong `45°` liền mạch.
  - **Cầu chéo (`5, 10`)**: Nối 2 ô chéo thành lối đi bát giác `45°`.
  - **Lõi bên trong (`15` + biến thể `16..19`)**: Đá lát Voronoi đa giác 5–6 cạnh khít nhau liền mạch (cấm dùng lưới gạch chữ nhật `90°` đơn điệu).

## 2. Quy Luật Khối 3D Vát Góc Đa Giác 8 Hướng (`PolygonalGridMesher`)
Mọi khối 3D trên lưới nguyên `(gx, gy, gz)` tự động kiểm tra láng giềng `N, E, S, W, UP, DOWN` để sinh mesh đa giác kín khít (`100%` manifold, không khe hở):
- **Vát góc dọc ngoài `45°` (`CHAMFER = 0.28m`)**: Chỉ áp dụng tại góc lồi thực sự (`!nA && !nB`). Khối đơn `1×1` tự thành cột bát giác 8 cạnh; cụm khối nối tiếp tự hợp nhất phần giữa và chỉ vát `45°` ở chu vi ngoài. Góc chung giữa 2 khối liền kề giữ nguyên tọa độ chung nên không bao giờ hở khe!
- **Vát mép đỉnh `45°` (`TOP_BEVEL = 0.14m`)**: Khi `!nUP`, toàn bộ cạnh chu vi đỉnh nghiêng `45°` nối vào mặt đỉnh, bọc bằng texture **Cỏ Tràn Mép Đá** (`THEME_CLIFF_GRASS`) hoặc **Đá Chóp Bát Giác** (`THEME_ASHLAR`).
- **Tường Đá Đa Giác Khít Mạch (Fitted Polygonal Masonry / Voronoi Cliff Strata)**: Thay gạch hộp chữ nhật bằng đá ngũ giác/lục giác ghép chặt kiểu tàn tích cổ; tự phân tầng Đỉnh / Giữa / Chân Đế (`Top / Mid / Base`) theo `nUP` và `nDN`.
- **Dốc & Cầu Thang Đa Giác `45°` (`CELL_RAMP_N/E/S/W`)**: Nối tầng cao `gy -> gy+1` mượt mà cả về hình ảnh lẫn vật lý `get_surface_height(x, z)`.

## 3. Tiêu Chuẩn Atlas Chống Lem UV (`32 texels/m`)
- Mọi atlas đa giác (`poly_ground_atlas`, `poly_block_atlas`) bắt buộc dùng định dạng padded `48×48` mỗi ô (`32×32` lõi + `8px` viền lặp) và shader [polygonal_world_atlas_pbr.gdshader](../../shaders/polygonal_world_atlas_pbr.gdshader) với `filter_nearest, repeat_disable`.
