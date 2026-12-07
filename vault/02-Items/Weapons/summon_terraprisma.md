---
id: summon_terraprisma
entity_type: item
order: 48
tier: 4
tags:
- item
- item/weapon
- item/summoner
name: Thánh Kiếm Quang Lăng Terraprisma
kind: summoner
weapon_class: Summoner
max_summons: 13
damage: 54
range: 18.5
proj_speed: 30.0
knockback: 6.5
cooldown: 0.18
mana_cost: 6
icon: res://assets/items/summon_terraprisma.png
glow:
- 0.62
- 0.94
- 1.0
desc: 54 Sát thương Triệu Hồi (Summoner · Tối đa 13 Kiếm) — Chuột trái gọi +1 kiếm, Chuột phải / Shift+Click gọi đủ 13 Thánh Kiếm Cầu Vồng bay chém 3D đa độ cao!
uses_vfx:
- vfx_terraprisma_blade
- vfx_terraprisma_slash
- vfx_slash_arc
dropped_by:
- boss_e5_seraphina_prism_empress
code_refs:
- scripts/core/game_data.gd
- scripts/combat/terraprisma_manager.gd
- scripts/multiplayer/peer_player_2d3d.gd
- shaders/terraprisma_blade.gdshader
- shaders/terraprisma_ribbon.gdshader
- scripts/main_game.gd
---

# Thánh Kiếm Quang Lăng Terraprisma (`summon_terraprisma`)

> **Loại vũ khí**: `Summoner` (Triệu Hồi) · **Tối đa**: `13` thanh tiên kiếm cầu vồng bay phấp phới đồng thời!  
> 54 Sát thương Triệu Hồi (`6 MP` / lần gọi) — Chuột trái gọi `+1` kiếm (đã đủ `13` kiếm thì kích hoạt tuyệt kỹ **Vạn Kiếm Quy Tông** tụ trận trên không rồi giáng mưa 13 kiếm xuyên tâm mục tiêu 3D), **Chuột phải** hoặc **Shift + Chuột trái** triệu hồi ngay đủ **13 Tiên Kiếm Quang Lăng** bay thành kiếm trận tiên hiệp phấp phới lụa kiếm khí 3D!

## Ngự Kiếm Phi Hành & Ngũ Tuyệt Kiếm Trận 3D Đa Độ Cao
1. **Đội hình Thiên Vũ Kiếm Dực & Song Long Hộ Chủ (Idle & Di Chuyển)**:
   - 11 thanh tiên kiếm xòe rộng theo hình cánh Khổng Tước / Liên Hoa 180° sau lưng với sóng nhấp nhô lan truyền, tua lụa chuôi kiếm phấp phới 8 khung và 13 dải lụa kiếm khí 3D đuôi én bay trong gió ngay cả khi đứng yên; đồng thời **2 thanh linh kiếm ngoài cùng** lượn mượt theo quỹ đạo **Số 8 Song Long Hộ Chủ** xung quanh người chơi. Khi chạy/nhảy/lướt, cả 13 thanh kiếm nghiêng cánh vuốt gió bám theo theo lò xo quán tính 3D.
2. **Ngũ Tuyệt Phi Kiếm 3D Đa Độ Cao (Tự động lùng diệt quái & Boss ở mọi độ cao `Y`)**:
   - **Du Long Xuyên Hoa (`Dragon Slalom`)**: Lượn sóng chữ S 3D uốn lượn xuyên qua mục tiêu kéo theo dải lụa cầu vồng dài 3–6m.
   - **Lưu Quang Phá Không (`Meteor Thrust`)**: Thu thế rung kiếm rồi lao 35 m/s xuyên tâm 3D, để lại hành lang Kiếm Ảnh tan mờ Bayer 4×4.
   - **Trảm Nguyệt Kiếm Vũ (`Crescent Moon Sweep`)**: Chém vòng cung 220° trên nhiều mặt phẳng nghiêng 3D kèm sóng trăng lưỡi liềm [[vfx_terraprisma_slash]].
   - **Liên Hoa Kiếm Luân (`Lotus Sword Wheel`)**: Xoay tròn con quay kiếm khí âm dương trên các vành quỹ đạo nghiêng quanh độ cao Boss.
   - **Vạn Kiếm Quy Tông (`Wanjian Convergence`)**: Toàn bộ 13 tiên kiếm bay vút kết thành **Đài Sen Thập Tam Kiếm** trên không (`+3.4m..+5.0m` trên đầu Boss), đồng loạt chĩa mũi khóa tâm rồi lao xuống liên hoàn 13 nhát cắt chéo không gian!
3. **Tối Ưu Mượt 60 FPS & Không Rung Màn Hình (Zero-Shake / Zero-Hitstop Pooling)**:
   - Mọi đòn chém từ kiếm triệu hồi Terraprisma đi qua nhánh `is_summon = true`, **loại bỏ hoàn toàn rung camera (`add_trauma`) và khựng thời gian (`trigger_hitstop`)**, tiết lưu hạt tia lửa/chữ sát thương và sử dụng **ring-buffer object pool (`56` Kiếm Ảnh + `20` nhát chém Trảm Nguyệt)** không cấp phát mới trong trận để giữ tốc độ khung hình mượt ngay cả khi cả 13 thanh kiếm đồng loạt tấn công.

## Liên kết đồ thị (Knowledge Graph)
- Thuộc hệ thống: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]] · [[sys_crafting_and_inventory]] · [[sys_mana_and_arcane_regen]]
- Công thức tạo ra: [[recipe_summon_terraprisma]]
- Nguồn thu thập / Rớt từ: [[boss_e5_seraphina_prism_empress]] (và trang bị sẵn Demo ở phím `[8]` Hotbar)
- Hiệu ứng 2D3D VFX: [[vfx_terraprisma_blade]], [[vfx_terraprisma_slash]], [[vfx_slash_arc]]
