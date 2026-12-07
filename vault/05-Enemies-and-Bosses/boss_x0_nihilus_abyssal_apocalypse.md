---
id: boss_x0_nihilus_abyssal_apocalypse
entity_type: boss
name: Đấng Hư Vô Nihilus [FINAL BOSS THỬ NGHIỆM]
boss_category: event
event_order: 8
campaign_mode: mode_3_hardmode
status: implemented
max_hp: 28000
touch_damage: 46
move_speed: 19.5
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
- vfx_nihilus_apocalypse_cinematic
- vfx_boss_defeat_nova
tags:
- boss
- boss/event
action_sheet_grid:
- 16
- 24
quad_size:
- 28.5
- 22.8
hit_radius: 4.2
sheet: res://assets/creatures/boss_x0_nihilus_abyssal_apocalypse
sigil_tex: res://assets/vfx/boss_skills/sigil_x0.png
bgm_track: boss_nihilus_apocalypse
arena_domain: Vực Thẳm Hư Vô Nhật Thực Tuyệt Vọng (Nihilus)
code_refs:
- tools/bake_final_boss_nihilus.py
- tools/bake_nihilus_apocalypse_vfx.py
- tools/lib_boss_sculptor.py
- scripts/entities/nihilus_hand_wraith.gd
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
> **Giai đoạn đề xuất**: [[mode_3_hardmode]] (Endgame / Sandbox Thử Nghiệm) · **HP Tổng**: `28000 HP`  
> **Vật phẩm triệu hồi**: [[item_sigil_nihilus]] (chế tạo qua [[recipe_sigil_nihilus]] tại [[station_altar]], hoặc gọi trực tiếp qua `[B]` / Bestiary / AI)  
> **Lãnh địa bầu trời**: `Vực Thẳm Hư Vô Nhật Thực Tuyệt Vọng (Nihilus)` · **Nhạc nền**: `bgm_boss_nihilus_apocalypse.wav` ([[sys_adaptive_soundtrack_bgm]])

## 1. Cấu Trúc Giải Phẫu 24 Góc Nhìn (8 Yaw × 3 Pitch) · Thân Nhà Thờ Gothic Cũ + 4 Tầng Cánh Mới + 4 Tay Xương Xoay Khớp + Đầu Lâu Giải Phẫu
Nihilus là thực thể siêu khổng lồ **24 góc nhìn 360° (`vframes = 24`, `forced_row = -1` đồng bộ góc xoay như 19 boss khác)** trên toàn bộ thân, đầu, 4 bàn tay xương, lõi ngực và 4 Oán Linh Bất Tử (**Thân Giáo Đường Hắc Diện Thạch–Vàng cổ điển với áo choàng rách tầng, 6 cặp xương sườn Gothic, giáp vai chóp nhọn & vòng Nhật Thực ở mặt trước kết hợp 4 tầng cánh Thiên Thần–Ác Quỷ gắn phía sau lưng `28.5m × 22.8m`**, `quad_y = 9.8m`, `16×24` khung `256×208` px; **Đầu Tử Thần Trùm Mũ Viền Vàng với hộp sọ người chuẩn giải phẫu sắc nét** `7.4m × 7.4m`; **4 Khớp Nối Cánh Tay Xương X-Quang 2 Đoạn Vai→Khuỷu→Cổ Tay** đồng bộ hướng xoay cổ tay tự nhiên cho cả 4 bàn tay):
1. **Tả Hạ Thủ Xiềng Xích (`TẢ HẠ THỦ`, `9.2m × 9.2m`, `4600 HP`, `boss_x0_nihilus_hand_ll`)**: Bàn tay xương X-Quang bọc thịt hư vô xanh đậm mod **Còng Cổ Tay Rune Tím, Xích Treo & Nhãn Xích Tâm Bàn Tay**. Khi bị phá hủy → sinh **Oán Linh Xiềng Xích Bất Tử (`nihilus_hand_wraith_0`)** truy sát người chơi gần nhất ở tốc độ `16.2 m/s` và spam Cầu Xích dẫn đường + Cầu Hố Đen hút 3D!
2. **Hữu Hạ Thủ Lưỡi Hái (`HỮU HẠ THỦ`, `9.2m × 9.2m`, `4600 HP`, `boss_x0_nihilus_hand_lr`)**: Bàn tay xương X-Quang mod **Móng Lưỡi Hái Đỏ Thẫm, Vây Dao Cắt Không Gian & Nhãn Xẻ Không Gian**. Khi bị phá hủy → sinh **Oán Linh Lưỡi Hái Bất Tử (`nihilus_hand_wraith_1`)** truy sát `17.8 m/s`, spam Lưỡi Hái Boomerang siêu tốc + Tia Cắt Chéo 3D!
3. **Tả Thượng Thủ Ác Mộng (`TẢ THƯỢNG THỦ`, `8.8m × 8.8m`, `4600 HP`, `boss_x0_nihilus_hand_ul`)**: Bàn tay xương X-Quang mod **Vòng Lư Hương Hồn Hỏa Ngọc Bích & Gai Xương Cổ Tay**. Khi bị phá hủy → sinh **Oán Linh Ác Mộng Bất Tử (`nihilus_hand_wraith_2`)** truy sát `15.6 m/s`, spam Xoắn Ốc 8 Hồn Cầu + Cột Ấn Chống Bay `10.5m`!
4. **Hữu Thượng Thủ Thời Không (`HỮU THƯỢNG THỦ`, `8.8m × 8.8m`, `4600 HP`, `boss_x0_nihilus_hand_ur`)**: Bàn tay xương X-Quang mod **Vòng Bánh Răng Thiên Văn Vàng-Lam & Khớp Thời Không**. Khi bị phá hủy → sinh **Oán Linh Thời Không Bất Tử (`nihilus_hand_wraith_3`)** truy sát `17.0 m/s`, spam Đạn Tạm Dừng Bắn Tỉa `34.5 m/s` + Tiểu Tử Quang Pixel Quét 3D!
5. **Lõi Chính Tâm Ngực (`LÕI CHÍNH` / `★LÕI`, `8.2m × 8.2m`, `9600 HP`, `boss_x0_nihilus_core`)**: **KHÓA TUYỆT ĐỐI (`🔒 PHÁ 4 TAY TRƯỚC!`)** — miễn nhiễm 100% sát thương cho tới khi **cả 4/4 Tay Xương Lõi Phụ bị đánh bại**! Khi cả 4 tay gãy, Lõi Chính phơi bày vào Pha 4; chỉ khi hạ gục Lõi Chính thì cả 4 Oán Linh Bất Tử mới bị hút sập và tan biến cùng boss!

### Cơ Chế Bay 3D Siêu Tốc, Nhịp Ra Đòn Dồn Dập, Hoạt Ảnh Xuất Hiện & Sụp Đổ Thân Thể
- **Bay 3D Siêu Tốc & Áp Sát Cực Nhanh**: `19.5 → 32.0 m/s` theo 4 pha (`+40%` tốc bay & bám trục Y `1.6m–14.5m`), kết hợp chiêu **Lướt Siêu Thanh Không Trung (`AERIAL_BLITZ`, `42.0 m/s`, kích hoạt sau mỗi chu kỳ áp sát)** để lại chuỗi tàn ảnh Pixel 2D3D dày đặc.
- **Tốc Độ Ra Đòn & Tốc Độ Chiêu Cường Hóa**: Nhịp tung chiêu `pace 0.68 → 0.36` (Pha 1–4), rút ngắn ~`35%` thời gian tụ lực/nghỉ giữa các loạt đòn, tăng `+34% → +56%` vận tốc đạn/kỹ năng cho cả 14 chế độ quỹ đạo 3D, quét 4 Pháo Tử Quang nhanh gấp ~`1.5×–1.85×` và cường hóa toàn bộ 4 Oán Linh Bất Tử (`15.6–17.8 m/s`, hồi chiêu `1.10–1.45s`).
- **Hoạt Ảnh Triệu Hồi 5 Giai Đoạn (`SPAWN_INTRO`, `5.40s`, [[vfx_nihilus_apocalypse_cinematic]])**: Khai mở Cổng Vực Thẳm Nhật Thực ở độ cao `21.5m` trên Song Trận Pháp `18.5m` + giáng 6 Trụ Quang Giáo Đường lục giác `26m` → Trụ Thiên Địa `30m` & 4 Tay Xương X-Quang lần lượt xé toạc không gian → lao thiên thạch bung 10 cánh kèm Hào Quang 12 Tia `16m`, 5 vòng sóng chấn động 3D & bão `38` lông vũ Hắc Thiên Thần → 4 Chùm Tia Phong Ấn Pixel-2D3D khóa Lõi Chính → sóng âm `30m` khai chiến!
- **Hoạt Ảnh Sụp Đổ & Đại Vụ Nổ Khải Huyền 5 Hồi (`8.60s`, [[vfx_nihilus_apocalypse_cinematic]])**: Hồi I Lõi Chính quá tải bắn Hào Quang 12 Tia & hút nổ 4 nhịp 4 Oán Linh Bất Tử → Hồi II Đứt lìa 4 Tay Xương, 36 đốt sống văng mảnh xương/lông vũ & thân 30m sập chấn động `36m` → Hồi III 8 Cột Trụ Khải Huyền `28m` trồi quanh xác đang nứt tan → Hồi IV Hố Đen Điểm Kỳ Dị `20m` co rút tĩnh lặng → Hồi V Đại Vụ Nổ Siêu Tân Tinh Khải Huyền xuyên trời `36m`, 7 tầng Hypernova, sóng xung kích cầu nghiêng 3D & mưa 60 lông vũ/mảnh vàng phá tan bầu trời Nhật Thực!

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
- Hiệu ứng: [[vfx_nihilus_colossal_deathray]] · [[vfx_nihilus_apocalypse_cinematic]] · [[vfx_boss_defeat_nova]]
