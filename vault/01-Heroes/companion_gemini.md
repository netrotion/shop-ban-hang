---
id: companion_gemini
entity_type: hero
name: Trợ Lý Gemini Star-Spirit (8-Dir 2D3D)
tags:
- hero
- system
sheet_prefix: res://assets/characters/companion_gemini
frame_px:
- 48
- 48
hframes: 8
vframes: 24
pitch_bands_deg:
- 8.5
- 28.0
- -16.0
quad_size:
- 1.5
- 1.5
hover_y: 1.28
idle_cols:
- 0
- 1
- 2
- 3
busy_cols:
- 4
- 5
- 6
- 7
code_refs:
- scripts/core/live_ai_bridge.gd
- tools/bake_game_assets.py
---

# Trợ Lý Gemini Star-Spirit (`companion_gemini`)

- Trợ lý AI đồng hành dạng **8-Direction Animated 2D3D Pixel-PBR (`48×48`)** bay bên vai nhân vật.
- **Chờ (cột 0–3)**: Sao 4 cánh xanh cyan-tím, mắt pixel cyan phát sáng.
- **Đang suy luận/sửa code Carbon-High (cột 4–7)**: Sao 4 cánh hóa vàng rực, mắt cười `^ ^` cùng 3 tia sao vàng quay 360°.
- Điều khiển bởi: [[sys_live_agent_studio]] · [[00-MOC-Gameplay-Graph]].
