---
id: 01-Architecture-and-Sync-Spec
entity_type: hub
name: Quy Trình Graph-First, Quy Tắc 24-View Đa Góc Nghiêng & Schema MCP
tags:
- hub
- system
code_refs:
- tools/gameplay_kg_engine.py
- tools/obsidian_kg_mcp.py
- AGENTS.md
- .agents/rules/character-multi-pitch-angles.md
---

# Quy Trình Graph-First & Schema Đồng Bộ MCP

## Quy tắc vàng cho mọi bản cập nhật Gameplay
1. **Tra cứu Graph trước khi sửa code**: Dùng MCP `terraria3d-kg` (`kg_search`, `kg_get_node`, `kg_impact_analysis`, `kg_trace_progression`) để biết chính xác mọi node, công thức, quái và file `.gd` liên quan.
2. **Cập nhật Node Obsidian trước**: Tạo hoặc sửa file `.md` trong `vault/` bằng `kg_upsert_entity` (hoặc chỉnh trực tiếp trong Obsidian) đầy đủ YAML frontmatter và `[[wikilinks]]`.
3. **Biên dịch đồng bộ sang Godot 4.4**: Chạy `kg_sync_gamedata(write_gdscript=True)` (hoặc `D:\Programs\PY312\python.exe tools/gameplay_kg_engine.py sync --write-gd`) để tự động xuất `ITEMS` & `RECIPES` sang `scripts/core/game_data.gd` và cập nhật `vault/.kg_cache/graph_snapshot.json`.
4. **Quy tắc Đa Góc Nhìn Nhân Vật (`8 Yaw × 3 Pitch = 24 Hàng`)**: Mọi nhân vật `hero_*` và `companion_*` bắt buộc bake đủ 3 dải góc dọc (`vframes: 24`): Hàng `0..7` Góc Ngang Chuẩn (`+8.5°`), Hàng `8..15` **Góc Nghiêng Trên (`+28.0°`)**, và Hàng `16..23` **Góc Nghiêng Dưới (`-16.0°`)** theo `.agents/rules/character-multi-pitch-angles.md`, kiểm chứng qua `exports/turnaround_multipitch_angles.png` & `exports/qa_13_character_multipitch_angles.png`.
5. **Implement logic mở rộng & kiểm chứng QA**: Implement các hiệu ứng/AI/icon mới trong `.gd` & `tools/bake_game_assets.py`, sau đó chạy `--fixed-fps 60 -- --capture-qa`.

## Danh sách 7 công cụ MCP (`terraria3d-kg`)
- `kg_status()` — Tổng quan node/edge, kiểm tra link hỏng & đối chiếu lệch dữ liệu với `game_data.gd`.
- `kg_search(query, entity_type, tag)` — Tìm kiếm node gameplay.
- `kg_get_node(node_id, depth)` — Đọc YAML + nội dung + đồ thị lân cận N bước.
- `kg_impact_analysis(node_id)` — Phân tích tác động ngược/xuôi tới công thức, vật phẩm, quái và file `.gd`.
- `kg_trace_progression(target_id)` — Truy ngược cây tiến trình nguyên liệu để chế tạo mục tiêu.
- `kg_upsert_entity(...)` — Tạo/cập nhật node Obsidian kèm ghi log tự động vào [[decisions-log]].
- `kg_sync_gamedata(write_gdscript=True)` — Đồng bộ trực tiếp Obsidian Graph -> `scripts/core/game_data.gd`.
