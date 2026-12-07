---
id: sys_ingame_chat
entity_type: system
name: Hệ Thống Chat Trong Game Kiểu Minecraft ([ENTER])
tags:
- system
- ui
- multiplayer
code_refs:
- scripts/ui/in_game_chat_box.gd
- scripts/core/game_chat_commands.gd
- scripts/multiplayer/multiplayer_session.gd
- scripts/ui/game_hud.gd
- scripts/main_game.gd
---

# Hệ Thống Chat Trong Game Kiểu Minecraft (`sys_ingame_chat`)

> Thanh chat truyền thống kiểu **Minecraft** đặt gọn tại **góc dưới bên trái** màn hình (`486 px` rộng, tự nâng lên trên thanh máu Boss khi đấu Boss để không bao giờ che khuất Hotbar hoặc Boss Bar). Toàn bộ tính năng chat với AI cũ đã được gỡ bỏ hoàn toàn.

## 1. Trải Nghiệm Mở / Đóng Chuẩn Minecraft
- **Phím `[ENTER]` (`KEY_ENTER` / `KEY_KP_ENTER`)**: Mở thanh nhập chat ở góc dưới trái, hiện khung lịch sử cuộn (tối đa `80` dòng gần nhất) và tập trung nhập liệu ngay lập tức.
- **Phím `/` (`KEY_SLASH`)**: Mở thanh chat có sẵn tiền tố `/` kèm dải gợi ý lệnh tự động 1 dòng.
- **Khi đang mở**:
  - `[ENTER]`: Gửi tin nhắn (nếu có nội dung) và tự đóng ngay thanh chat; nếu trống thì đóng thanh chat.
  - `[ESC]`: Hủy và đóng thanh chat mà không bật Pause Menu.
  - `[UP]` / `[DOWN]`: Duyệt lại lịch sử tin nhắn và lệnh đã gửi.
  - `[TAB]`: Tự động hoàn thiện tên lệnh `/` hoặc tham số đầu tiên.
- **Khi đang đóng (Chế độ thụ động)**: Ẩn thanh nhập (`MOUSE_FILTER_IGNORE`). Tối đa `8` tin nhắn gần nhất hiện trên dải nền tối bán trong suốt (`rgba(8, 10, 18, 0.56)`), giữ sáng `5.5s` rồi mờ dần biến mất hoàn toàn sau `7.0s`.

## 2. Chat Người Chơi, Sự Kiện Thế Giới & Đồng Bộ LAN
- **Tin nhắn thường** (không bắt đầu bằng `/`): Hiển thị dạng `<Tên> nội dung`, đồng bộ tin cậy tới toàn bộ người chơi trong phòng Co-op LAN qua `MultiplayerSession.broadcast_chat_message(...)` (`@rpc("any_peer", "reliable")`).
- **Thông báo sự kiện**: Tự động ghi lại sự kiện vào/rời phòng LAN, triệu hồi Boss, hạ gục Boss và tử trận kiểu Minecraft.

## 3. Lệnh `/` Trong Game (`GameChatCommands`)
- `/help` — Xem danh sách lệnh chat khả dụng.
- `/give <item_id> [số_lượng]` — Nhận vật phẩm bất kỳ trong `GameData.ITEMS` (hỗ trợ cả `all` hoặc gói trang bị).
- `/summon <boss_id|slime|raider|golem>` — Triệu hồi Boss hoặc quái vật gần người chơi.
- `/tp <x> <z>` hoặc `/tp home` — Dịch chuyển tức thì.
- `/time <day|sunset|night>` — Đổi thời gian ngày/hoàng hôn/đêm.
- `/gamemode <survival|creative>` · `/god` — Bật/tắt chế độ Bất Tử / Sáng Tạo.
- `/heal` — Hồi đầy HP và Mana.
- `/skin <hero_id>` — Đổi ngoại hình nhân vật 24-view (`hero_unicorn`, `hero_purin`, `hero_chiikawa`, `hero_hachiware`, `hero_usagi`, `hero_courage_eggplant`, `hero_tapi_potato`, `hero_lollipop_kid`, `hero_propeller_hamster`, `hero_wanderer`, `hero_vanguard`).
- `/kill [mobs|boss|all]` — Dọn quái hoặc Boss đang hiện diện.
- `/me <hành_động>` — Gửi dòng hành động biểu cảm `* Tên hành_động` (đồng bộ LAN).
- `/clear` — Xóa lịch sử chat trên màn hình.

## Liên kết đồ thị (Knowledge Graph)
- [[00-MOC-Gameplay-Graph]] · [[sys_multiplayer_and_coop_raid]] · [[sys_game_menu_save_and_settings]] · [[sys_sandbox_dev]]
