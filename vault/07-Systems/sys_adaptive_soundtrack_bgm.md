---
id: sys_adaptive_soundtrack_bgm
entity_type: system
name: Hệ Thống Nhạc Nền Stereo 14 Bản (5 Thế Giới + 9 Chủ Đề Boss Độc Bản Chuẩn Terraria 1.4)
tags:
- system
- audio
code_refs:
- scripts/core/audio_manager.gd
- scripts/main_game.gd
- scripts/ui/game_hud.gd
- scripts/ui/game_menu_modal.gd
- scripts/core/live_ai_director.gd
- tools/compose_terraria_style_bgm.py
- scripts/core/campaign_roster.gd
- scripts/entities/boss_base.gd
---

# Hệ Thống Nhạc Nền Stereo 14 Bản Chuẩn Hòa Âm Terraria 1.4 (`sys_adaptive_soundtrack_bgm`)

> Toàn bộ nhạc nền của **Aetherfall: Terraria 3D2D** gồm **14 bản nhạc Stereo 44.1 kHz 16-bit nguyên bản 100%** (5 bản thế giới & menu + **9 bản nhạc Boss đặc trưng theo từng chủng loại Boss**), sáng tác theo ngôn ngữ hòa âm lai *Hybrid Electronic-Orchestral* của Scott Lloyd Shelly (*Terraria 1.4*) với `PolyBLEP Saw/PWM`, lọc cộng hưởng 4 cực STFT, Hợp Xướng 3-Formant, Dàn Dây/Kèn Đồng & seamless tail-wrapped looping (`loop_jump < 0.005`).

## 1. 5 Bản Nhạc Thế Giới & Giao Diện (`assets/audio/bgm_*.wav`)
| Track ID | Tên Bản Nhạc | BPM & Hòa Âm | Ngữ Cảnh Tự Động |
| --- | --- | --- | --- |
| `bgm_title` | **Khởi Đầu Hành Trình (Menu)** | `96 BPM` · `D Maj + Bb/C` | Màn Hình Chính Title Screen |
| `bgm_town_day` | **Thánh Địa Bình Yên (Làng NPC)** | `108 BPM` · `G Maj / Cm6` | Quảng Trường Thánh Địa Ban Ngày bên 6 NPC |
| `bgm_overworld` | **Gió Sớm Thảo Nguyên (Ngày)** | `136 BPM` · `D Maj + F/Bb` | Khám Phá Thảo Nguyên / Hoàng Hôn |
| `bgm_night` | **Đêm Tinh Vân Cổ Điện (Đêm)** | `88 BPM` · `E Aeolian / Phrygian` | Ban Đêm Trăng Sao |
| `bgm_underground` | **Mạch Ngầm Tinh Thể (Hang Mỏ)** | `114 BPM` · `G Dorian / #11` | Đào Mỏ / Khai Thác Tinh Thể |

## 2. 9 Bản Nhạc Boss Đặc Trưng Theo Từng Loại Boss (`assets/audio/bgm_boss*.wav`)
| Track ID | Tên Chủ Đề Boss | BPM & Hòa Âm | Chủng Loại Boss Sử Dụng |
| --- | --- | --- | --- |
| `bgm_boss_royal` | **Vương Triều Lăng Kính** | `148 BPM` · `G Mixolydian / Lydian` | Boss Hoàng Gia & Linh Thú: [[boss_s1_prism_slime_emperor]], [[boss_e1_sakura_stag_kami]] |
| `bgm_boss_crypt` | **Giao Hưởng Cổ Mộ & Tinh Nhãn** | `152 BPM` · `C Harmonic Minor` | Boss Cổ Mộ & Nhãn Tinh: [[boss_s2_astral_watcher_oculus]], [[boss_s3_warden_graveknight]] |
| `bgm_boss_wild_hive` | **Thịnh Nộ Rừng Sâu & Vực Xà** | `160 BPM` · `F# Dorian / Phrygian` | Boss Côn Trùng, Mãng Xà & Thần Mộc: [[boss_s4_vespera_matriarch]], [[boss_s5_abyssal_wyrm_ouroboros]], [[boss_s9_verdant_behemoth_sylvanus]] |
| `bgm_boss` | **Cuồng Nộ Huyết Nguyệt** | `156 BPM` · `D Phrygian Dominant` | Boss Huyết Nguyệt & Hỏa Ngục: [[boss_malakor]], [[boss_s7_magma_bastion_vulcan]] |
| `bgm_boss_clockwork` | **Bánh Răng Thời Không** | `164 BPM` · `A Minor Industrial` | Boss Cơ Giới & Không Hạm: [[boss_s8_chrono_twins_castor_pollux]], [[boss_e3_sky_galleon_tempest]] |
| `bgm_boss_abyss_eclipse` | **Thủy Triều & Nhật Thực Cổ Đại** | `158 BPM` · `E Phrygian Byzantine` | Boss Hải Vương, Nhật Thực & Sa Mạc: [[boss_s10_leviathan_tidemaster]], [[boss_s11_eclipse_archbishop_solaris]], [[boss_e4_mirage_sand_sphinx]] |
| `bgm_boss_carnival` | **Vũ Hội Hóa Trang Đêm Hắc Hỏa** | `162 BPM` · `B Harmonic Minor` | Boss Lễ Hội Ma Quái: [[boss_e2_bloodmoon_jester]], [[boss_e6_pumpkin_dreadlord_samhain]] |
| `bgm_boss_empress` | **Thánh Chiến Quang Tinh** | `170 BPM` · `C#m <-> E / C# Maj` | Boss Nữ Đế Khúc Xạ Cầu Vồng: [[boss_e5_seraphina_prism_empress]] |
| `bgm_boss_cosmic_final` | **Phán Quyết Đấng Kiến Tạo Vĩnh Hằng** | `174 BPM` · `Fm -> Ab -> Db Lyd -> F Maj` | Boss Tối Thượng (Final & Superboss): [[boss_s12_aetherion_eternal_architect]], [[boss_e7_omega_chronos_prime]] |

## 3. Tự Động Chuyển Bài Theo Boss & Điều Khiển
- Khi bất kỳ Boss nào trong 19 Boss đang chiến đấu (`!boss.is_defeated`), `_sync_adaptive_bgm()` tự động gọi `boss.get_bgm_track()` crossfade mượt (`0.45s`) sang đúng bản nhạc nền đặc trưng của loại Boss đó, và trả về nhạc thế giới khi hạ gục Boss.
- Hỗ trợ phím `[N]`, Menu `[ESC]` ([[sys_game_menu_save_and_settings]]) và `[Tab]` AI Studio ([[sys_live_agent_studio]]).

## Liên kết đồ thị (Knowledge Graph)
- [[00-MOC-Gameplay-Graph]] · [[boss_malakor]] · [[boss_e5_seraphina_prism_empress]] · [[boss_s12_aetherion_eternal_architect]] · [[boss_e7_omega_chronos_prime]] · [[sys_game_menu_save_and_settings]] · [[sys_live_agent_studio]] · [[sys_sandbox_dev]]
