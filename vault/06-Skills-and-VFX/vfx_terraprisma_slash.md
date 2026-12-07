---
id: vfx_terraprisma_slash
entity_type: vfx
name: Kiếm Quang Trảm Nguyệt Terraprisma (Wuxia Cross-Moon Slash)
tags:
- vfx
- vfx/summoner
- vfx/wuxia
sheet_prefix: res://assets/vfx/vfx_terraprisma_slash
frame_px:
- 80
- 80
hframes: 8
vframes: 1
code_refs:
- scripts/combat/terraprisma_manager.gd
- tools/bake_game_assets.py
- shaders/terraprisma_blade.gdshader
---

# Kiếm Quang Trảm Nguyệt Terraprisma (`vfx_terraprisma_slash`)

- Bảng VFX 2D3D Pixel-PBR 8 khung hình (`8×1` ô `80×80` = `640×80`, đồng bộ Albedo + 3D Normal + Selective HDR Emissive) dành cho các cú chém kiếm hiệp của vũ khí Triệu Hồi [[summon_terraprisma]]:
  - **Cols 0..1**: Bùng phát tia kiếm quang sắc mảnh & lóe tinh tú 4 cánh ngay tại điểm cắt không gian 3D.
  - **Cols 2..4**: Vầng trăng lưỡi liềm kiếm khí uốn lượn 2 tầng kèm vệt chém chữ thập phụ và mảnh cánh hoa tinh quang bắn tung.
  - **Cols 5..7**: Kiếm khí tan mờ thanh thoát thành bụi sao lăng kính theo đúng hướng vectơ chém 3D (hỗ trợ nhuộm động 13 sắc cầu vồng).
- Liên kết: [[summon_terraprisma]] · [[vfx_terraprisma_blade]] · [[boss_e5_seraphina_prism_empress]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
