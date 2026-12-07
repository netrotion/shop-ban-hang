---
id: sys_polygonal_world_blocks
entity_type: system
name: Hệ Thống Liên Kết Khối Đa Giác Chặt Chẽ (Dual-Grid & 3D Chamfered Meshing)
tags:
- system
- campaign
code_refs:
- scripts/world/polygonal_grid_mesher.gd
- scripts/world/world_3d_map.gd
- shaders/polygonal_world_atlas_pbr.gdshader
- tools/bake_game_assets.py
- .agents/rules/polygonal-world-connectivity.md
---

# Hệ Thống Liên Kết Khối Đa Giác Chặt Chẽ (`sys_polygonal_world_blocks`)

> Giữ nguyên phong cách đồ họa Pixel-PBR `32 texels/m` hiện tại nhưng loại bỏ hoàn toàn bố cục khối hộp `90°` cứng ngắc bằng 2 quy luật liên kết toán học chặt chẽ trong `PolygonalGridMesher`:

## 1. Dual-Grid 16 Trạng Thái cho Mặt Phẳng (`poly_ground_atlas`)
- Lưới logic `1m × 1m` kết hợp lưới vẽ dịch `+0.5m` với mặt nạ 4 góc `mask = NW*8 + NE*4 + SE*2 + SW*1` (`0..15`) trên atlas padded `4×5` (`48×48` mỗi ô, viền đệm `8px` chống lem UV).
- Tự động biến mọi góc vuông thành góc vát bát giác `45°`, vát góc lõm `45°`, cầu nối chéo `45°` và lát lõi đá đa giác Voronoi khít mạch thay cho `BoxMesh` chữ nhật cũ ở Quảng Trường Thánh Địa.

## 2. Khối 3D Vát Góc Đa Giác 8 Hướng (`poly_block_atlas`)
- Kiểm tra láng giềng `N, E, S, W, UP, DOWN` trên lưới nguyên `(gx, gy, gz)`:
  - **Vát góc dọc `45°` (`0.28m`)** chỉ tại góc lồi ngoài (`!nA && !nB`) — khối đơn `1×1` thành trụ bát giác, cụm khối lớn hợp nhất liền khối không khe hở!
  - **Vát mép đỉnh `45°` (`0.14m`)** bọc cỏ tràn mép (`THEME_CLIFF_GRASS`) hoặc đá chóp (`THEME_ASHLAR`), kèm tường đá đa giác ngũ giác/lục giác ghép chặt kiểu tàn tích cổ.
  - **Dốc & Cầu Thang `45°`** (`CELL_RAMP_N/E/S/W`) đồng bộ hoàn hảo với va chạm cao độ `World3DMap.get_ground_y` và xây dựng trực tiếp bằng [[item_brick]]!

- Liên kết: [[00-MOC-Gameplay-Graph]] · [[sys_dungeon_portals_and_progress]] · [[sys_sandbox_dev]] · [[item_brick]]
