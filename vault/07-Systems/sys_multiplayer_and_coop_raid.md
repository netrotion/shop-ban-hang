---
id: sys_multiplayer_and_coop_raid
entity_type: system
name: Hệ Thống Nhiều Người Chơi (Multiplayer LAN & Co-op Raid) & Boss Đa Mục Tiêu
tags:
- system
- system/multiplayer
- system/combat
code_refs:
- scripts/multiplayer/peer_player_2d3d.gd
- scripts/multiplayer/multiplayer_session.gd
- scripts/ui/multiplayer_modal.gd
- scripts/entities/boss_base.gd
- scripts/entities/boss_malakor.gd
- scripts/entities/campaign_boss.gd
- scripts/main_game.gd
---

# Hệ Thống Nhiều Người Chơi & Boss Đa Mục Tiêu (`sys_multiplayer_and_coop_raid`)

## 1. Kiến Trúc Song Song: Mạng LAN (`ENetMultiplayerPeer`) + Tổ Đội Co-op Raid (`1–6 Người`)
- **Mạng LAN / Localhost (`ENet UDP :7777`)**: Tạo phòng (`Host`) & Vào phòng (`Join IP:Port`) trong bảng `[U]`, đồng bộ vị trí, hoạt ảnh 24 góc nhìn, skin, vũ khí cầm tay (`20 Hz` qua `@rpc`) và đồng bộ sự kiện triệu hồi Boss, sát thương Boss, bắn đạn phép, dựng công trình & ném vật phẩm chia sẻ cho đồng đội (`[G]`).
- **Tổ Đội Co-op Raid Nhanh (`1P → 6P`)**: Cho phép thêm ngay 1–5 Đồng Đội Thợ Săn 24 góc nhìn (`PeerPlayer2D3D`) với vai trò riêng ([[hero_hachiware]] Linh Pháp tầm xa, [[hero_vanguard]] Hộ Vệ cận chiến, [[hero_usagi]] Cung Tinh cơ động, [[hero_purin]] Hỗ trợ, [[hero_unicorn]] Chiến Mã) tự né vòng nguy hiểm, áp sát tấn công Boss & uống máu khi thấp HP — đồng nhất danh sách mục tiêu sống (`combat_targets`) với người chơi LAN thật.
- **Cơ chế Hồi Sinh Co-op (`4.5s`)**: Trong chế độ nhiều người chơi (`N > 1`), khi 1 người gục sẽ đếm ngược `4.5s` hồi sinh tại Quảng Trường Thánh Điện; Boss chỉ rút lui nếu **toàn đội cùng gục (Party Wipe)**.

## 2. Công Thức Tăng Sức Mạnh Boss Theo Số Lượng Người Chơi (`N = 1..8`)
- **Máu Tối Đa (`mp_hp_mult`)**: `1.0 + 0.68 × (N - 1) - 0.02 × (N - 1) × max(0, N - 2)`
  - `1P: ×1.00` · `2P: ×1.68` · `3P: ×2.32` · `4P: ×2.92` (`Malakor 1500 → 4380 HP`) · `5P: ×3.48` · `6P: ×4.00`.
  - Hỗ trợ **co giãn trực tiếp giữa trận** (giữ nguyên `% HP` hiện tại khi có người vào/ra phòng).
- **Sát Thương (`mp_dmg_mult`)**: `min(1.75, 1.0 + 0.14 × (N - 1))` (`2P: ×1.14`, `3P: ×1.28`, `4P: ×1.42`).
- **Tốc Độ Ra Chiêu (`mp_pace_mult`)**: `max(0.72, 1.0 - 0.06 × (N - 1))` (rút ngắn thời gian chờ giữa các chuỗi chiêu tới `-28%`).
- **Giới Hạn Quái Triệu Hồi & Chiến Lợi Phẩm**: Tăng giới hạn lính Boss (`3 + N - 1`) và nhân phần thưởng rơi theo `N` người chơi khi hạ Boss.

## 3. Thích Nghi Chiêu Thức Boss Tấn Công Đa Mục Tiêu (Toàn Bộ 19 Boss)
- **Đổi Aggro Thông Minh**: Tính điểm đe dọa (`threat_map`) theo sát thương gây ra + khoảng cách + xoay mục tiêu định kỳ.
- **[[boss_malakor]] (6 Chuỗi Chiêu)**:
  1. `BLOODMOON_CLEAVE`: Quạt sóng kiếm vào mục tiêu chính **+ phóng sóng kiếm truy kích dự đoán hướng di chuyển vào toàn bộ đồng đội khác**.
  2. `PHANTOM_CHARGE`: Tăng số nhịp xung kích (`+min(2, N - 1)`), mỗi nhịp **khóa sang người chơi tiếp theo (`P1 → P2 → P3 → P4`)** kèm dải cảnh báo sàn mới.
  3. `ABYSSAL_METEORS`: Gọi **vòng cảnh báo 3D & trụ Hắc Diện mọc đồng loạt dưới chân MỌI người chơi đang sống** cùng lúc.
  4. `SKY_GUILLOTINE`: Nhảy bổ mục tiêu chính đồng thời thả **vòng Ám Lôi phụ (`2.45m`) lên toàn bộ đồng đội** và bắn cầu truy kích khi chạm đất.
  5. `ECLIPSE_VORTEX`: Tăng số cánh xoáy tinh vân + xen kẽ bắn cầu tốc độ cao nhắm thẳng từng người chơi.
  6. `RIFT_AMBUSH`: Dịch chuyển **ám tập người chơi đứng xa nhất (hậu tuyến)** kèm sóng kiếm chữ X đa hướng.
- **18 Boss Hành Trình & Sự Kiện (`CampaignBoss`)**: `ATTACK_A` nhảy/húc đổi mục tiêu theo chuỗi; `ATTACK_B` bắn kèm loạt đạn nhắm tới từng đồng đội; `ATTACK_C` gọi vòng cảnh báo trụ đồng loạt dưới chân tất cả người chơi.

## 4. Đồng Bộ Quyền Uy Mạng LAN (Authoritative Sync & Bug Fixes)
- **Đồng Bộ Hạ Gục Boss Tuyệt Đối (`boss_defeated` + 15Hz `_rpc_boss_state`)**: Sát thương mạng áp dụng chính xác không tung xúc xắc crit 2 lần; ngay khi Boss về `0 HP` trên bất kỳ máy nào sẽ phát sự kiện tin cậy `boss_defeated`, xóa sạch lập tức toàn bộ đạn/vòng nguy hiểm/sóng xung kích thù địch trên mọi máy và đồng bộ trạng thái Boss 15Hz từ Host để người chơi khác không bao giờ còn nhìn thấy Boss sống hay dính sát thương sau khi hạ gục.
- **Đồng Bộ Skin, Nhân Vật & Vật Phẩm Cầm Tay Chính Xác**: Gọi đúng `Actor2D3DVisual.set_sheets(...)` khi đổi skin đồng đội từ xa, xóa sạch `equipped_item_id` khi chuyển sang ô hotbar rỗng (`""`), đồng bộ `aim_pitch_deg` và số kiếm [[summon_terraprisma]] đang triệu hồi.
- **Hoạt Ảnh Chết Mảnh Cơ Thể 3D & Bia Mộ Pixel 2D3D `R.I.P <Tên>` Đồng Bộ Mạng**: Phát sự kiện tin cậy `player_died` giúp mọi người chơi thấy mảnh cơ thể bay tung tóe vật lý 3D và bia mộ Pixel 2D3D 24 góc nhìn [[prop_player_gravestone]] kèm dòng `R.I.P <tên người chơi>` hiện đúng tại vị trí đồng đội ngã xuống.

## Liên kết đồ thị
- Bản đồ tổng: [[00-MOC-Gameplay-Graph]]
- Hệ thống chiến đấu & vật lý: [[sys_combat_and_physics]] · [[03-Campaign-Master-Scenario]]
- Boss tiêu biểu: [[boss_malakor]] · [[summon_terraprisma]]
