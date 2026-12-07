---
id: sys_live_agent_studio
entity_type: system
name: Antigravity Agent Studio ([TAB]) & Obsidian KG MCP
tags:
- system
code_refs:
- scripts/ui/agent_studio_panel.gd
- scripts/core/live_ai_bridge.gd
- scripts/core/live_ai_director.gd
- tools/antigravity_live_daemon.py
- tools/obsidian_kg_mcp.py
---

# Antigravity Agent Studio ([TAB]) & Obsidian KG MCP (`sys_live_agent_studio`)

> Giao diện trợ lý AI **Lumina (Gemini 4 Carbon-High)** bố trí ở **phía giữa bên phải** màn hình:
> - **Khi đóng**: Thẻ chân dung pixel `56×64` (`ui_ai_avatar.png`) neo giữa cạnh phải kèm huy hiệu `[ tab ] chat AI` bấm 1 chạm để mở.
> - **Khi mở (`[TAB]`)**: Khung chat midnight có **thanh gợi ý lệnh tự động theo từ khóa đang gõ (`suggest_completions`)**, 6 nút hành động nhanh (`👹 Gọi Boss`, `🎒 Lấy Items`, `⚔ Đồ Cuối`, `🪨 2 Golem`, `📋 45 Items`, `🔍 Chẩn Đoán`), thẻ nhật ký thực thi lệnh màu xanh ngọc (`⚡ LUMINA • THỰC THI TRONG GAME`), thanh công cụ dọc 3 icon bên phải (`Chat AI` · `Live Debug [F3/F4]` · `Update & Rollback`) và chân dung Lumina đổi mắt ánh kim khi đang xử lý.
> - **Hệ Thống Chạy Lệnh Trực Tiếp 2 Tầng (`LiveAiDirector` + `LiveAiBridge` RPC)**:
>   - **Tầng 1 (Tức thì `< 3ms`)**: Hiểu tiếng Việt có/không dấu, tự sửa lỗi chính tả (`triệu hồi boxx`, `gollem`, `itmes`), tách câu ghép nhiều vế (`"triệu hồi boxx và lấy huyết nguyệt đại kiếm, 10 tinh thể aether"`), hỗ trợ lệnh `/slash` (`/summon`, `/boss`, `/give`, `/drop`, `/equip`, `/items`, `/build`, `/tp`, `/god`, `/heal`, `/zoom`, `/clear`), tự động tra cứu trọn bộ **45 items** trong `GameData.ITEMS` & các gói tiếp tế/rớt đồ 2D3D.
>   - **Tầng 2 (Agent Tool-Calling RPC)**: Hỗ trợ thực thi mảng lệnh JSON thời gian thực qua `live_bridge/live_commands.json` và `outbox_reply.json["commands"]` từ `tools/antigravity_live_daemon.py` mà không cần reload scene.
> - Kết nối trực tiếp [[companion_gemini]], Obsidian Gameplay Knowledge Graph (`vault/`) và MCP server `terraria3d-kg`.

- Liên kết: [[00-MOC-Gameplay-Graph]] · [[01-Architecture-and-Sync-Spec]]
