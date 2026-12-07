---
id: sys_combat_and_physics
entity_type: system
name: Hệ Thống Chiến Đấu, Cầm Dụng Cụ 2D3D & Vật Lý 2.5D/3D
tags:
- system
- held-tools-2d3d
code_refs:
- scripts/entities/player_2d3d.gd
- scripts/entities/held_item_2d3d.gd
- shaders/held_item_2d3d_pbr.gdshader
- scripts/combat/projectile_3d.gd
- scripts/combat/vfx_manager.gd
- scripts/entities/dropped_item.gd
- tools/bake_boss_skill_vfx.py
- scripts/world/sky_and_backdrop.gd
- scripts/core/campaign_roster.gd
- scripts/combat/terraprisma_manager.gd
- scripts/combat/class_combat_system.gd
- scripts/ui/game_hud.gd
- scripts/ui/campaign_hub_modal.gd
---

# Hệ Thống Chiến Đấu, Cầm Dụng Cụ 2D3D & Vật Lý 2.5D/3D (`sys_combat_and_physics`)

> Di chuyển WASD theo góc nhìn camera, nhảy (`JUMP_VEL=9.4`), lướt [[skill_dash]], cận chiến [[vfx_slash_arc]], chưởng [[vfx_sword_wave]] / [[vfx_star_bolt]], sát thương chí mạng (20% ×1.6 + hitstop 32ms + camera trauma).

## Hệ Thống Cầm Dụng Cụ & Bê Vật Phẩm Đa Góc Độ × 4 Tư Thế Cho Từng Skin (`HeldItem2D3D`)
- **Toàn bộ 45 dụng cụ, vũ khí, giáp, phụ kiện & vật phẩm** (`[[pickaxe_copper]]`, `[[pickaxe_iron]]`, `[[pickaxe_aether]]`, `[[sword_explorer]]`, `[[sword_rune]]`, `[[sword_bloodmoon]]`, `[[staff_starlight]]`, `[[item_torch]]`, bình máu/mana, gỗ, đá, bàn chế tạo, lò nung, quặng, tinh thể, bùa biến hình...) được bake đồng bộ theo **4 Dải Góc Chiếu 3D (`8×24` ô `48×48` = `384×1152`)** vào `assets/items/held_items_2d3d_{albedo,normal,emissive}.png` (`Band 0`: 3/4 chuẩn & DroppedItem, `Band 1`: Góc nghiêng ngang/xoay thân 3D, `Band 2`: Nghiêng trên `+28°`, `Band 3`: Nghiêng dưới `-16°`).
- **4 Tư Thế Hold/Carry Độc Lập (`8 cột` = `4 tư thế × 2 lớp chiều sâu`)**:
  - **Cột `0..1` (`tool` — Nắm Cán Vũ Khí / Công Cụ)**: Kiếm & Cúp, nghiêng sẵn sàng chiến đấu + nghiêng theo góc ngắm lên/xuống (`aim_pitch_deg`) và vung cung chém `82°`.
  - **Cột `2..3` (`raised` — Giơ Cao Đuốc / Trượng / Gậy Phép)**: `[[item_torch]]`, `[[staff_starlight]]`, `[[skin_chiikawa]]`, `[[skin_usagi]]`, `[[skin_unicorn]]` — khuỷu tay gập thấp rồi nâng cao ngang đầu/vai để soi sáng hang hoặc niệm phép, kèm nhịp vung niệm phép `48°`.
  - **Cột `4..5` (`carry` — Bê 1 Tay Ngửa Lòng Bàn Tay / Đệm Chân Thú)**: Bình máu/mana, quặng, phôi, tinh thể, mũ, ủng, phụ kiện — lòng bàn tay/đệm chân ngửa nâng đỡ đáy vật phẩm, hiển thị ~90% vật phẩm rõ nét.
  - **Cột `6..7` (`heavy` — Bê 2 Tay Ôm Trước Ngực *Two-Handed Heavy Carry*)**: Gỗ sồi, đá, gạch, bàn chế tạo, lò nung, giáp thân, khiên lướt — Góc thứ 3 có thêm bàn tay/chân thú phụ từ phía trong ôm đỡ góc đối diện; Góc thứ nhất hiển thị **đồng thời cả 2 tay trái & phải đặc trưng của từng skin** cùng nâng vật phẩm nặng!
- **Đa Góc Nhìn 24-View TP (`8×105` = `384×5040`) & 3-Pitch FP (`8×21` = `512×1344`)**:
  - Góc Thứ 3 (`tp_grips_2d3d`) bake đủ **7 Skin × 3 Dải Nghiêng Dọc (`+8.5°`, `+28.0°`, `-16.0°`) × 5 Góc Xoay Ngang Chính (`FRONT`, `3/4 FRONT`, `SIDE`, `3/4 BACK`, `BACK`)** (lật đối xứng phủ đủ 24 góc nhìn khớp 1:1 với `Actor2D3DVisual`). Ở góc nhìn từ phía sau (`3/4 BACK` & `BACK`), tự động **đảo lớp mu bàn tay (Dorsal Layer Swap)** đưa mu tay/găng giáp lên phía trước và đặt vật phẩm phía trước bàn tay (tuyệt đối không lật ngược đệm chân hồng ra sau và thụt vai gọn sau áo choàng).
  - Góc Thứ Nhất (`fp_hands_2d3d`) hỗ trợ **3 dải góc ngẩng/cúi camera** (`Level`, `Nhìn Xuống +18°`, `Nhìn Lên -14°`) đồng bộ cả tay và 4 góc chiếu vật phẩm.
  - **7 Tạo Hình Tay Độc Bản (không dùng chung mẫu)**: **Hamster Kỳ Lân** (tay hamster trắng oải hương + dây ruy-băng cầu vồng + bàn tay hồng 4 ngón giữ gọn bên hông không che sừng Kỳ Lân), **Chiikawa** (tay gấu trắng tròn thuần khiết + đệm bàn chân hồng pastel), **Hachiware** (lông vai xanh chuyển liền mạch không viền đen sang cẳng tay trắng + 3 đệm ngón mèo), **Usagi** (tay thỏ vàng kem thon nhanh nhẹn + đệm hồng), **Purin** (tay cún pudding mũm mĩm + đệm cỏ ba lá nâu caramel + sao vàng vai), **Kaelen** (tay áo xanh thẫm xắn + giáp da thắt khóa đồng + găng hở ngón), **Vanguard** (tay giáp đỏ hoàng gia + vây rồng vàng + găng thép đinh tán vàng + viên ngọc rune đỏ phát sáng HDR).
  - **Đồ rớt 2D3D (`DroppedItem`)**: dùng chung `shaders/held_item_2d3d_pbr.gdshader` + `held_items_2d3d` Band 0 (`rows 0..5`) để nhận ánh sáng 3D normal map thật và bóng đổ theo mặt trời.

## Hệ Thống Chiến Đấu Boss Đa Pipeline, Vòng Cảnh Báo 3D & Tàn Ảnh 2D3D
- **Pipeline Chiêu Thức Boss 5 Bước (`Telegraph → Windup → Execute → Aftermath → Recovery`)**: Chuẩn hóa cho [[boss_malakor]] với 3 Phase leo thang (`1500 HP`: `100%→65%`, `65%→30%`, `≤30%`), 6 Attack Pipeline riêng biệt và sheet hành động 20 cột (`idle`, `walk`, `cleave`, `leap_slam`, `cast_roar`) kết hợp biến dạng nén-giãn (`squash & stretch`) và cung bay 3D thật.
- **VFX Cảnh Báo & Nguy Hiểm Địa Hình (`VfxManager`)**: Hỗ trợ `spawn_ground_telegraph()` (vòng nguy hiểm 2 lớp nở dần theo thời gian), `spawn_abyssal_pillar()` (cột năng lượng Hắc Diện 3D bùng nổ gây sát thương AoE qua `last_erupted_hazards`), và `spawn_boss_afterimage()` (tàn ảnh ma 2D3D mờ dần ở Layer 2) cũng như đạn sóng kiếm [[vfx_sword_wave]] xuyên thấu cho Boss với bộ chống chạm trùng mỗi khung hình (`hit_ids[0]`).

## Hệ Thống Hoạt Ảnh Kết Liễu & Hậu Hạ Gục Boss (`After-Defeated Finale` cho 19 Boss)
- Thay vì biến mất tức thì ở `0 HP`, toàn bộ **19 Boss** (`BossMalakor` + 18 `CampaignBoss` kế thừa `BossBase`) kích hoạt chuỗi hoạt ảnh **After-Defeated 3 Hồi (`2.15s`) + Đài Chiến Tích Hậu Hạ Gục (`7.5s`)**:
  - **Hồi I (`0.00 → 0.34` — Choáng Váng, Rung Chấn & Chuỗi Nổ Phụ)**: Boss giật lùi, rung ngang theo lưới pixel (`46 Hz`), chớp trắng/màu phase, tách tàn ảnh ma và nổ chuỗi tiểu bùng nổ quanh thân (đồng thời dọn sạch mọi đạn & vòng nguy hiểm thù địch để bảo vệ người chơi).
  - **Hồi II (`0.34 → 0.74` — Gục Ngã Theo Chủng Loại & Vết Nứt Năng Lượng Pixel)**: Chuyển động riêng theo 6 archetype (`royal_leap` xẹp rộng xuống đất, `aerial_tempest`/`astral_beam` nghiêng xoắn rơi đáp đất, `serpent_tidal` quằn quại lún thân, `citadel_siege`/`malakor_native`/`cosmic_architect` quỳ gục nặng nề) trong khi shader `char_2d3d_pbr.gdshader` (`defeat_dissolve`) rạch các vết nứt phát quang HDR `2×2` pixel trên cả sprite lẫn bóng đổ mặt trời 3D.
  - **Hồi III (`0.74 → 1.00` — Siêu Tân Tinh Tan Vỡ [[vfx_boss_defeat_nova]])**: Bùng nổ ấn linh hồn 8-frame `96×96`, cột ánh sáng linh hồn 3D bắn thẳng lên trời, 2 vòng xung kích vô hại (`harmless = true`) và tan rã hoàn toàn thành hạt pixel sáng bay lên.
  - **Hồi IV (Hậu Hạ Gục — Suối Kho Báu 360° & Đài Chiến Tích `7.5s`)**: Bắn tung chiến lợi phẩm theo quỹ đạo parabol 360° (`DroppedItem.setup_thrown`), để lại **Đài Chiến Tích Linh Hồn 3D (`★ CHIẾN TÍCH: <TÊN BOSS> ★`)** xoay chậm trên nền trận pháp + chuyển nhạc nền mượt về khu vực hòa bình.

## Quy Luật Chiến Đấu 3 Chiều Theo Độ Cao (True 3D Elevation Combat) & Vũ Khí Summoner 13 Kiếm
- **Ngắm & Tấn Công Đa Độ Cao (`_compute_3d_combat_aim`)**: Tia ngắm chuột / tâm ngắm bắn tia trực tiếp vào hộp va chạm 3D thật (`get_combat_center_3d()` & `get_combat_half_height()`) của quái đang nhảy, quái trên vách cao và Boss đang bay (`air_height`), hoặc bắn tự do theo góc ngẩng/cúi 3D (`pitch_deg`).
- **Đạn Bay 3D Tự Do (`Projectile3D`) & Chém Nghiêng 3D**: Đạn sóng kiếm [[vfx_sword_wave]] & tinh cầu [[vfx_star_bolt]] bay theo vectơ vận tốc 3D `(vx, vy, vz)` không còn bị dính sát mặt phẳng `Y`, nghiêng góc bay theo độ cao và kiểm tra va chạm khối trụ-elip 3D `(XZ + Y)`.
- **Vũ Khí Triệu Hồi [[summon_terraprisma]] (Tối Đa 13 Thánh Kiếm [[vfx_terraprisma_blade]])**: Đội hình đôi cánh 13 sắc cầu vồng sau lưng người chơi, tự động lao lên cao hoặc bổ nhào 3D với 3 thế kiếm (*Đâm Xuyên Tàn Ảnh*, *Xoay Lưỡi Cưa 720°*, *Trảm Vòng Cung Trên Không*).
- **Hoạt Ảnh Chết Người Chơi 3D & Bia Mộ `R.I.P <Tên>`**: Khi bất kỳ người chơi nào gục ngã (`0 HP`), cơ thể vỡ tung thành 14 mảnh 3D theo đúng bảng màu skin + hạt huyết sắc nảy vật lý 3D trên mặt đất, rồi dựng lên **Bia Mộ Đá Rêu 3D** có nến linh hồn và bảng chữ `R.I.P <tên người chơi>`.

## Đại Tu Toàn Bộ 19 Boss (Ngoại Hình 24-View, 19 Texture Chiêu Thức Độc Bản & 19 Bầu Trời Lãnh Địa)
- **19 Bộ Texture Chiêu Thức Độc Bản (0 Dùng Chung Texture)**: Mỗi Boss sở hữu 1 bộ đạn 2D3D Pixel-PBR (`6×8`, Albedo + 3D Normal + Selective HDR Emissive) và 1 ấn trận pháp sàn `64×64` riêng biệt trong `assets/vfx/boss_skills/`: [[vfx_boss_s1_royal_gel_prism]] · [[vfx_boss_s2_astral_eye_ray]] · [[vfx_boss_s3_crypt_soul_scythe]] · [[vfx_boss_s4_vespera_honey_stinger]] · [[vfx_boss_s5_ouroboros_drill_fang]] · [[vfx_boss_s6_malakor_blood_crescent]] · [[vfx_boss_s7_vulcan_magma_meteor]] · [[vfx_boss_s8_chrono_gear_lance]] · [[vfx_boss_s9_sylvanus_thorn_lotus]] · [[vfx_boss_s10_leviathan_storm_trident]] · [[vfx_boss_s11_solaris_eclipse_corona]] · [[vfx_boss_s12_aetherion_cosmic_comet]] · [[vfx_boss_e1_hanami_sakura_petal]] · [[vfx_boss_e2_pierrot_crimson_card]] · [[vfx_boss_e3_tempest_sky_cannonball]] · [[vfx_boss_e4_sphinx_ankh_sandblade]] · [[vfx_boss_e5_seraphina_prism_lance]] · [[vfx_boss_e6_samhain_jack_lantern]] · [[vfx_boss_e7_omega_phase_xblade]].
- **19 Bầu Trời & Ánh Sáng Lãnh Địa Động (`SkyAndBackdrop` + `pixel_sky_lowpoly.gdshader`)**: Thay vì dùng chung Huyết Nguyệt đỏ, mỗi Boss biến đổi mượt 4 dải bầu trời, tinh vân, mặt trăng/mặt trời, mây 2.5D, núi xa, sương mù, ánh sáng định hướng và hạt môi trường theo bảng màu lãnh địa riêng (tăng cường từ P1 → P2 → P3 và tan biến khi Boss bị hạ).
- **9 Chủ Đề Nhạc Nền Boss Độc Bản**: Đồng bộ với [[sys_adaptive_soundtrack_bgm]].

## Hệ Thống Chiêu Thức Boss Không Chiến 3D, Nhắm Trục Y & Vụ Nổ Khối Cầu Diện Rộng (`3D Anti-Air Boss Skills & Volumetric Sphere AoE`)
- **Thiết kế đối trọng với Cánh 3D Bay Lượn ([[acc_wings_starlight]] · [[acc_wings_architect]])**: Thay vì chỉ đánh trên mặt phẳng `XZ` cố định, toàn bộ 19 Boss được nâng cấp theo đúng chủng loại & bản sắc (Không Chiến/Tinh Không, Chúa Tể Có Cánh [[boss_malakor]], Cự Thú Kéo Xích/Phòng Không và Boss Khởi Nguyên):
  - **Tia Laser 3D Nghiêng 2 Mặt Chéo (`VfxManager.spawn_hazard_lane`)**: Tự động dựng khối tia 2 dải vuông góc xoay theo trục 3D `(from_p -> to_p)` khi có chênh lệch độ cao `Y`, kiểm tra va chạm khoảng cách đoạn thẳng 3D thật tới tâm người chơi `(X, Y, Z)` trong `main_game.gd`.
  - **Vụ Nổ Khối Cầu Không Trung 3D (`VfxManager.spawn_aerial_sphere_aoe` & `spawn_aerial_nova_burst`)**: Cảnh báo 3 vòng con quay tinh thể trực giao (`X/Y/Z`) + lõi cầu đa diện nở dần ngay tại tọa độ bay `(X, Y, Z)` của người chơi kèm vòng chiếu mặt đất, phát nổ sát thương hình cầu 3D (`is_sphere_3d: true`).
  - **Cột Năng Lượng Xuyên Trời (`spawn_tall_sigil`, cao `8.0m–11.6m`)**: Mở rộng chiều cao va chạm thật của trụ Hắc Diện/Ánh Sáng/Dung Nham/Quỹ Đạo theo `pillar_height`, chấm dứt tình trạng bay qua ngọn trụ mà không trúng.
  - **Không Chiến Thích Ứng Độ Cao & Lực Hút/Kéo Trục Y (`get_adaptive_hover_height`, `emit_pull_push_3d`, `fire_radial_3d`)**: Các Boss không chiến & siêu Boss ([[boss_s12_aetherion_eternal_architect]], [[boss_e5_seraphina_prism_empress]], [[boss_e7_omega_chronos_prime]], Vespera, Orbis, Castor & Pollux, Solaris, Thalassor, Skydrake) tự nâng độ cao theo người chơi bay; các chiêu xích hồn/dây leo/lỗ đen kéo cả trục `Y`; đạn xoáy `spiral_expand` leo cao (`climb_vel`), đạn chùm `spherical_3d` nổ đa vĩ độ và va chạm thân Boss kiểm tra giao cắt trục `Y` 3 chiều thật.

## Final Boss Thử Nghiệm Khổng Lồ Đa Bộ Phận (`boss_x0_nihilus_abyssal_apocalypse`) & Vũ Khí Tử Quang
- **Chiến Đấu Đa Bộ Phận 6 Chi Độc Lập (`has_multi_parts()` / `get_targetable_parts()`)**: [[boss_x0_nihilus_abyssal_apocalypse]] sở hữu 6 bộ phận giải phẫu tách biệt (`THIÊN NHÃN`, `TẢ THỦ`, `HỮU THỦ`, `TẢ DỰC`, `HỮU DỰC`, và `LÕI KỲ DỊ` được niêm phong `🔒` cho tới khi đủ điều kiện mở khóa).
  - `TerraprismaManager.step_blades` tự động truy vấn `get_targetable_parts()`, lọc các bộ phận chưa vỡ và chưa niêm phong trong bán kính mở rộng (`+14.0m`), chia đều 13 Thánh Kiếm [[vfx_terraprisma_blade]] lên từng bộ phận (`targets[bi % targets.size()]`) và gắn `part_id` vào từng đòn đánh.
  - `ClassCombatSystem` nâng cấp `_collect_sphere_hits`, `_collect_cone_hits`, `_collect_ray_hits`, vùng Thánh Hóa Paladin và Bầy Ong Tinh Linh (`_pick_bee_target` / `_step_bees`) để quét chuẩn xác hộp va chạm 3D của từng bộ phận Boss và trả `part_id` tương ứng.
- **Vũ Khí Chiến Lợi Phẩm [[scepter_nihilus_apocalypse]] (`168 DMG · 14 MP`)**: Tung tia Tử Quang 3D dài `22.0m` (`1.18×` sát thương xuyên phá đa bộ phận qua `spawn_hazard_lane` + `_collect_ray_hits`) kèm 3 Nhãn Cầu Kỳ Dị `homing` ([[vfx_nihilus_colossal_deathray]]).
- **HUD Áp Chế, Thanh Giải Phẫu 6 Bộ Phận & Vùng Thoát Khống Chế (`GameHud`)**:
  - **Viền Màn Hình Hư Vô (`_dread_edges`)**: 4 cạnh màn hình tự động phủ tối đỏ thẫm–tím theo `get_dread_intensity()` hoặc khi người chơi bị khống chế.
  - **Thanh Giải Phẫu 6 Bộ Phận (`_boss_parts_row`)**: Tự mở rộng `_boss_panel` thêm `26px` khi gặp Boss đa bộ phận, hiển thị % HP từng bộ phận với mã màu theo trạng thái (Hoạt động / Nguy kịch / Niêm phong `🔒` / Lộ Lõi `★` / Đã phá `✗PHÁ`).
  - **Cảnh Báo Khống Chế (`_cc_panel`)**: Hiển thị tên hiệu ứng khống chế, thời gian còn lại và thanh tiến độ nhấn `[SPACE / A / D] Vùng Thoát!` theo `get_active_cc_hud_info()`.

- Liên kết: [[00-MOC-Gameplay-Graph]] · [[01-Architecture-and-Sync-Spec]] · [[sys_camera_3modes]] · [[boss_malakor]] · [[boss_s12_aetherion_eternal_architect]] · [[boss_e5_seraphina_prism_empress]] · [[boss_e7_omega_chronos_prime]] · [[boss_x0_nihilus_abyssal_apocalypse]] · [[item_sigil_nihilus]] · [[scepter_nihilus_apocalypse]] · [[vfx_nihilus_colossal_deathray]] · [[acc_wings_starlight]] · [[acc_wings_architect]] · [[vfx_boss_defeat_nova]] · [[summon_terraprisma]] · [[vfx_terraprisma_blade]] · [[hero_courage_eggplant]] · [[sys_adaptive_soundtrack_bgm]]
