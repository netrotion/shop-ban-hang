---
id: vfx_terraprisma_blade
entity_type: vfx
name: Tiên Kiếm Quang Lăng 2D3D 32-Frame (Terraprisma Wuxia Jian)
tags:
- vfx
- vfx/summoner
- vfx/wuxia
sheet_prefix: res://assets/vfx/vfx_terraprisma_blade
frame_px:
- 80
- 80
hframes: 8
vframes: 4
code_refs:
- scripts/combat/terraprisma_manager.gd
- scripts/multiplayer/peer_player_2d3d.gd
- tools/bake_game_assets.py
- shaders/terraprisma_blade.gdshader
- shaders/terraprisma_ribbon.gdshader
---

# Tiên Kiếm Quang Lăng 2D3D 32-Frame (`vfx_terraprisma_blade`)

- Bảng VFX Pixel-PBR 32 khung hình (`8×4` ô `80×80` = `640×320`, đồng bộ Albedo + 3D Normal + Selective HDR Emissive) được điêu khắc lại toàn diện theo dáng **Trường Kiếm Tiên Hiệp thanh mảnh (Wuxia Celestial Jian)** với kiếm cách Liên Hoa hoàng kim, rãnh kiếm chạy tia sao sáng liên tục và **song tua lụa chuôi kiếm bay phấp phới 8 khung hình**:
  - **Row 0 (`cols 0..7`) — Ngự Kiếm Phấp Phới (`Hover & Escort Flutter`)**: Tiên kiếm thanh mảnh uốn lượn nhẹ kèm 2 dải tua lụa chuôi kiếm sóng hình sin 8 khung, ánh tinh quang trượt dọc sống kiếm và 2 linh hoa xoay quanh kiếm cách.
  - **Row 1 (`cols 0..7`) — Lưu Quang Xuyên Vân (`High-Speed Pierce & Dragon Slalom`)**: Mũi kiếm phá không bọc nón xung kích kim cương, song dải kiếm khí lưỡng dực cuộn sóng liên tục phía sau.
  - **Row 2 (`cols 0..7`) — Liên Hoa Kiếm Luân (`Yin-Yang Crescent Sword Vortex`)**: Tiên kiếm xoay tròn 45° mỗi khung kéo theo song vệt lưỡi liềm âm dương thon nhọn (loại bỏ hoàn toàn kiểu bánh xe cứng).
  - **Row 3 (`cols 0..7`) — Trảm Nguyệt Kiếm Khí (`Sweeping Moon-Cleave`)**: 8 khung hoạt ảnh vung kiếm chém vòng cung 185° bung mở dải trăng lưỡi liềm hai tầng sắc bén.
- Phối hợp cùng shader [terraprisma_blade.gdshader](file:///d:/LEVIETHUNG/SOURCE%20CODE/terraria3d/shaders/terraprisma_blade.gdshader) (hiệu ứng ánh xà cừ lăng kính + tan mờ Bayer 4×4 mượt cho Kiếm Ảnh) và [terraprisma_ribbon.gdshader](file:///d:/LEVIETHUNG/SOURCE%20CODE/terraria3d/shaders/terraprisma_ribbon.gdshader) (13 dải lụa kiếm khí 3D đuôi én bay phấp phới theo quỹ đạo thực).
- Liên kết: [[summon_terraprisma]] · [[vfx_terraprisma_slash]] · [[boss_e5_seraphina_prism_empress]] · [[sys_combat_and_physics]] · [[00-MOC-Gameplay-Graph]]
