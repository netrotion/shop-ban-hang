---
id: boss_x0_nihilus_abyssal_apocalypse
entity_type: boss
name: Đấng Hư Vô Nihilus [FINAL BOSS THỬ NGHIỆM]
boss_category: event
event_order: 8
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 22000
touch_damage: 38
move_speed: 4.2
summon_item: item_sigil_nihilus
drops:
- scepter_nihilus_apocalypse
- item_core_crimson
- item_bar_aether
- item_soul_ectoplasm
- item_shard_solar
- item_worldtree_fruit
uses_vfx:
- vfx_nihilus_colossal_deathray
- vfx_boss_defeat_nova
tags:
- boss
- boss/event
action_sheet_grid:
- 4
- 4
quad_size:
- 26.5
- 21.2
hit_radius: 4.2
sheet: res://assets/creatures/boss_x0_nihilus_abyssal_apocalypse
sigil_tex: res://assets/vfx/boss_skills/sigil_x0.png
bgm_track: boss_nihilus_apocalypse
arena_domain: Vực Thẳm Hư Vô Nhật Thực Tuyệt Vọng (Nihilus)
code_refs:
- tools/bake_final_boss_nihilus.py
- tools/lib_boss_sculptor.py
- scripts/entities/boss_final_experimental.gd
- scripts/entities/boss_skills/boss_skills_nihilus.gd
- scripts/core/campaign_roster.gd
- scripts/combat/terraprisma_manager.gd
- scripts/combat/class_combat_system.gd
- scripts/combat/projectile_3d.gd
- scripts/combat/vfx_manager.gd
- scripts/entities/player_2d3d.gd
- scripts/ui/game_hud.gd
- scripts/ui/campaign_hub_modal.gd
---

# Đấng Hư Vô Nihilus [FINAL BOSS THỬ NGHIỆM] (`boss_x0_nihilus_abyssal_apocalypse`)

> **Phân loại**: *Final Boss Thử Nghiệm Khổng Lồ Đa Bộ Phận (`X0` — Boss thứ 20)*  
> **Giai đoạn đề xuất**: [[mode_3_hardmode]] (Endgame / Sandbox Thử Nghiệm) · **HP Tổng**: `22000 HP`  
> **Vật phẩm triệu hồi**: [[item_sigil_nihilus]] (chế tạo qua [[recipe_sigil_nihilus]] tại [[station_altar]], hoặc gọi trực tiếp qua `[B]` / Bestiary / AI)  
> **Lãnh địa bầu trời**: `Vực Thẳm Hư Vô Nhật Thực Tuyệt Vọng (Nihilus)` · **Nhạc nền**: `bgm_boss_nihilus_apocalypse.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Cấu Trúc Giải Phẫu 6 Bộ Phận Độc Lập Khổng Lồ 100% Pixel 2D3D (Colossal Multi-Part Boss)
Nihilus là thực thể đồ sộ choán ngợp toàn màn hình (**thân chính `26.5m × 21.2m`**, `quad_y = 9.2m`, sải cánh & song trảo thực tế **`~30m × 21m`**, rộng gấp `~13×` người chơi `2.0m`, camera zoom `1.62×` + tiêu điểm `y = +6.1m`) với **100% thành phần đồ họa True Pixel 2D3D PBR** (`Albedo + 3D Normal + Selective HDR Emissive`, `FILTER_NEAREST`, tuyệt đối không dùng khối hộp/hình học 3D thô):
1. **Thiên Nhãn Trán (`THIÊN NHÃN`, `9.2m × 9.2m`, sheet `192×192` px/frame)**: Con mắt trung tâm trên vương miện nhật thực — nguồn phát **Pháo Tử Quang Nhật Thực Hư Vô** 100% Pixel 2D3D ([[vfx_nihilus_colossal_deathray]]).
2. **Tả Thủ (`TẢ THỦ`, `9.4m × 9.4m`, sheet `192×192` px/frame)**: Bàn tay trái mang Lưỡi Hái & Xiềng Xích Hư Không nối thân qua **4 chuỗi đốt sống Pixel 2D3D (`boss_x0_nihilus_vertebra_*`, 9 đốt xoay tiếp tuyến)**.
3. **Hữu Thủ (`HỮU THỦ`, `9.4m × 9.4m`, sheet `192×192` px/frame)**: Bàn tay phải điều khiển Lư Hương Ác Mộng & Gông Cùm Trọng Trường.
4. **Tả Dực Hư Vô (`TẢ DỰC`, `7.2m × 7.2m`, sheet `160×160` px/frame)**: Cánh trái tạo Bão Mưa Sao Băng, Quả Cầu Hố Đen Pixel 2D3D (`vfx_boss_x0_nihilus_doom_sphere_*`) & Mê Cung Xiềng Xích.
5. **Hữu Dực Hư Vô (`HỮU DỰC`, `7.2m × 7.2m`, sheet `160×160` px/frame)**: Cánh phải phóng Đàn Vệ Tinh Nhật Thực & Lưỡi Cắt Không Gian.
6. **Lõi Kỳ Dị Tâm Ngực (`LÕI KỲ DỊ` / `★LÕI`, `8.0m × 8.0m`, sheet `176×176` px/frame)**: Ban đầu được **niêm phong bảo hộ (`🔒`)**; mở khóa lộ điểm yếu chí tử kèm vụ nổ Supernova Pixel 2D3D khi các bộ phận ngoại vi bị phá hủy (`✗PHÁ`) hoặc chuyển pha!

Toàn bộ vũ khí tầm xa, tia quét 3D, `TerraprismaManager` (phân bổ đều 13 Thánh Kiếm lên các bộ phận còn sống & chưa niêm phong) và `ClassCombatSystem` (Sphere / Cone / Ray / Bầy Ong Tinh Linh) đều nhắm & truyền `part_id` riêng cho từng bộ phận.

## 2. Cơ Chế Khống Chế (CC Struggle) & Áp Chế Kinh Hoàng (Abyssal Dread Vignette)
- **Viền Màn Hình Hư Vô (`_dread_edges`)**: 4 cạnh màn hình tự động rung tối sắc đỏ thẫm–tím hư vô tỷ lệ theo `get_dread_intensity()` khi Nihilus tụ lực Deathray hoặc trói người chơi.
- **Khống Chế & Vùng Thoát (`get_active_cc_hud_info`)**: Các chiêu *Xiềng Xích Tội Đồ*, *Gông Cùm Trọng Trường*, *Lồng Giam Ngưng Đọng Thời Không* khóa chuyển động người chơi và bật thanh cảnh báo **Vùng Thoát (`[SPACE / A / D]`)** trên HUD.

## 3. Bộ 22 Tuyệt Kỹ Độc Bản (4 Pha Leo Thang)
1. `PHÁO TỬ QUANG NHẬT THỰC HƯ VÔ` ([[vfx_nihilus_colossal_deathray]])
2. `XIỀNG XÍCH TỘI ĐỒ ÁP CHẾ`
3. `SONG TRẢO NGHIỀN NÁT ĐẠI ĐỊA`
4. `MƯA LỆ THIÊN NHÃN HƯ KHÔNG`
5. `LƯỠI HÁI RẠCH TOẠC KHÔNG GIAN`
6. `LƯ HƯƠNG ÁC MỘNG ĐẢO ĐIÊN`
7. `VÒNG XOÁY BÁNH RĂNG TẬN THẾ`
8. `GÔNG CÙM TRỌNG TRƯỜNG ĐÈ BẸP`
9. `LỒNG GIAM NGƯNG ĐỌNG THỜI KHÔNG`
10. `BÀN TAY HỐ ĐEN NUỐT CHỬNG`
11. `THẬP TỰ QUANG LƯỚI PHÁN QUYẾT`
12. `ĐÀN VỆ TINH NHẬT THỰC TRUY SÁT`
13. `SONG TỬ QUANG CẮT ĐÔI BẦU TRỜI`
14. `VŨ ĐIỆU NĂM CHI BẤT TỬ`
15. `BÃO MƯA SAO BĂNG HỦY DIỆT`
16. `MÊ CUNG XIỀNG XÍCH HƯ VÔ`
17. `TIẾNG THÉT VỠ VỤN LINH HỒN`
18. `NHỊP ĐẬP TRÁI TIM ĐIỂM KỲ DỊ`
19. `TỨ ĐẠI TỬ QUANG QUAY CUỒNG`
20. `CƠN MƯA HỒN CỐT VẠN KIẾP`
21. `TĨNH LẶNG TUYỆT ĐỐI TRƯỚC TẬN THẾ`
22. `KHẢI HUYỀN HƯ VÔ — VỤ NỔ KỲ DỊ CUỐI CÙNG`

## 4. Chiến Lợi Phẩm Rớt Ra
- [[scepter_nihilus_apocalypse]] × 1 (**Quyền Trượng Hư Vô Tử Quang** — 168 DMG, tia 22m + 3 Nhãn Cầu Kỳ Dị truy sát)
- [[item_core_crimson]] × 8
- [[item_bar_aether]] × 20
- [[item_soul_ectoplasm]] × 12
- [[item_shard_solar]] × 10
- [[item_worldtree_fruit]] × 5

## Liên kết đồ thị (Knowledge Graph)
- Hệ thống liên quan: [[00-MOC-Gameplay-Graph]] · [[sys_combat_and_physics]] · [[sys_world_events_and_endgame]] · [[sys_adaptive_soundtrack_bgm]]
- Chuỗi triệu hồi: [[recipe_sigil_nihilus]] → [[item_sigil_nihilus]] → [[boss_x0_nihilus_abyssal_apocalypse]] → [[scepter_nihilus_apocalypse]]
- Đối chiếu Superboss endgame: [[boss_s12_aetherion_eternal_architect]] · [[boss_e7_omega_chronos_prime]] · [[boss_malakor]]
- Di chuyển đối kháng: [[skill_dash]] · [[acc_wings_starlight]] · [[acc_wings_architect]]
- Hiệu ứng: [[vfx_nihilus_colossal_deathray]] · [[vfx_boss_defeat_nova]]
