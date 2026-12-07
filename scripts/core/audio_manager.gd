class_name AudioManager
extends Node

## Pooled 8-channel SFX player + Studio Stereo Dual-Deck Crossfading Adaptive BGM Engine.
## Plays 15 original 44.1 kHz 16-bit Stereo Terraria 1.4-style Hybrid Electronic-Orchestral themes:
##   - title             : "Khúc Dạo Đầu Vương Quốc Aether"        (Title Screen / Menu)
##   - town_day          : "Thánh Địa Bình Yên"                     (Peaceful Sanctuary NPC Town Day)
##   - overworld         : "Gió Sớm Thung Lũng Aether"              (Overworld Exploration / Dusk)
##   - night             : "Đêm Sao Thánh Điện Cổ"                  (Moonlit Night)
##   - underground       : "Mạch Tinh Thể Sâu Thẳm"                 (Caverns / Active Mining)
##   - boss              : "Cuồng Nộ Huyết Nguyệt"                  (S6 Malakor · S7 Vulcanus)
##   - boss_royal        : "Hành Khúc Hoàng Gia Pha Lê"             (S1 Gelora · E1 Hanami)
##   - boss_crypt        : "Khúc Cầu Hồn Thánh Điện Cổ"             (S2 Orbis · S3 Ossian)
##   - boss_wild_hive    : "Cơn Cuồng Nộ Rừng Sâu & Tổ Ong"         (S4 Vespera · S5 Ouroboros · S9 Sylvanus)
##   - boss_clockwork    : "Giao Hưởng Bánh Răng Thời Không"        (S8 Castor & Pollux · E3 Skydrake)
##   - boss_abyss_eclipse: "Nhật Thực Vực Thẳm Cuồng Phong"         (S10 Thalassor · S11 Solaris · E4 Aurea)
##   - boss_carnival     : "Vũ Hội Huyết Nguyệt & Bí Ngô"           (E2 Pierrot · E6 Samhain)
##   - boss_empress      : "Bản Giao Hưởng Cầu Vồng Cực Quang"      (E5 Seraphina Prism Empress)
##   - boss_cosmic_final      : "Phán Quyết Đấng Kiến Tạo Vĩnh Hằng"     (S12 Aetherion · E7 Omega-Zero)
##   - boss_nihilus_apocalypse: "Khúc Khải Huyền Hư Vô Tuyệt Vọng"       (X0 Đấng Hư Vô Nihilus)

const BGM_TITLES: Dictionary = {
	"title": "Khúc Dạo Đầu Vương Quốc Aether (Menu)",
	"town_day": "Thánh Địa Bình Yên (Làng NPC)",
	"overworld": "Gió Sớm Thung Lũng Aether (Ngày)",
	"night": "Đêm Sao Thánh Điện Cổ (Đêm)",
	"underground": "Mạch Tinh Thể Sâu Thẳm (Hang)",
	"boss": "Cuồng Nộ Huyết Nguyệt (Boss Malakor / Vulcanus)",
	"boss_royal": "Hành Khúc Hoàng Gia Pha Lê (Boss Gelora / Hanami)",
	"boss_crypt": "Khúc Cầu Hồn Thánh Điện Cổ (Boss Orbis / Ossian)",
	"boss_wild_hive": "Cơn Cuồng Nộ Rừng Sâu & Tổ Ong (Boss Vespera / Sylvanus)",
	"boss_clockwork": "Giao Hưởng Bánh Răng Thời Không (Boss Castor-Pollux / Skydrake)",
	"boss_abyss_eclipse": "Nhật Thực Vực Thẳm Cuồng Phong (Boss Thalassor / Solaris / Aurea)",
	"boss_carnival": "Vũ Hội Huyết Nguyệt & Bí Ngô (Boss Pierrot / Samhain)",
	"boss_empress": "Bản Giao Hưởng Cầu Vồng Cực Quang (Boss Seraphina)",
	"boss_cosmic_final": "Phán Quyết Đấng Kiến Tạo Vĩnh Hằng (Final Boss Aetherion / Omega)",
	"boss_nihilus_apocalypse": "Khúc Khải Huyền Hư Vô Tuyệt Vọng (Final Boss Nihilus)",
}

const MANUAL_CYCLE: Array[String] = [
	"", "title", "town_day", "overworld", "night", "underground",
	"boss", "boss_royal", "boss_crypt", "boss_wild_hive", "boss_clockwork",
	"boss_abyss_eclipse", "boss_carnival", "boss_empress", "boss_cosmic_final",
	"boss_nihilus_apocalypse",
]

var _sfx_players: Array[AudioStreamPlayer] = []
var _sfx_idx: int = 0
var _bgm_a: AudioStreamPlayer
var _bgm_b: AudioStreamPlayer
var _active_deck: int = 0
var _crossfade_t: float = 1.0
var _crossfade_dur: float = 1.2
var bgm_target_db: float = -10.5

var _current_bgm: String = ""
var manual_bgm_track: String = ""
var _sfx_streams: Dictionary = {}
var _bgm_streams: Dictionary = {}
var muted: bool = false


func _ready() -> void:
	for _i in range(8):
		var p := AudioStreamPlayer.new()
		p.volume_db = -6.0
		add_child(p)
		_sfx_players.append(p)

	_bgm_a = AudioStreamPlayer.new()
	_bgm_a.volume_db = bgm_target_db
	add_child(_bgm_a)

	_bgm_b = AudioStreamPlayer.new()
	_bgm_b.volume_db = -48.0
	add_child(_bgm_b)

	var sfx_names: Array[String] = [
		"mine_hit", "block_break", "place", "pickup", "jump",
		"swing", "magic", "enemy_hit", "hurt", "craft",
		"heal", "boss_roar", "boss_explode",
	]
	for n in sfx_names:
		var st: AudioStreamWAV = AssetLoader.load_wav("res://assets/audio/sfx_" + n + ".wav", false)
		if st != null:
			_sfx_streams[n] = st

	for b in [
		"title", "town_day", "overworld", "night", "underground",
		"boss", "boss_royal", "boss_crypt", "boss_wild_hive", "boss_clockwork",
		"boss_abyss_eclipse", "boss_carnival", "boss_empress", "boss_cosmic_final",
		"boss_nihilus_apocalypse",
	]:
		var bst: AudioStreamWAV = AssetLoader.load_wav("res://assets/audio/bgm_" + b + ".wav", true)
		if bst != null:
			_bgm_streams[b] = bst


func play_sfx(name_id: String, pitch_var: float = 0.08, vol_db: float = -6.0) -> void:
	if muted or not _sfx_streams.has(name_id):
		return
	var p: AudioStreamPlayer = _sfx_players[_sfx_idx]
	_sfx_idx = (_sfx_idx + 1) % _sfx_players.size()
	var st: AudioStreamWAV = _sfx_streams[name_id]
	p.stream = st
	p.volume_db = vol_db
	p.pitch_scale = randf_range(1.0 - pitch_var, 1.0 + pitch_var)
	p.play()


func set_bgm(track_id: String, fade_dur: float = 1.2) -> void:
	if not _bgm_streams.has(track_id):
		return
	if track_id == _current_bgm:
		var cur_p: AudioStreamPlayer = _bgm_a if _active_deck == 0 else _bgm_b
		if not muted and not cur_p.playing:
			cur_p.volume_db = bgm_target_db
			cur_p.play()
		return

	var prev_deck: AudioStreamPlayer = _bgm_a if _active_deck == 0 else _bgm_b
	var had_prev: bool = (_current_bgm != "" and prev_deck.playing)
	_active_deck = 1 - _active_deck
	var next_deck: AudioStreamPlayer = _bgm_a if _active_deck == 0 else _bgm_b

	_current_bgm = track_id
	next_deck.stream = _bgm_streams[track_id] as AudioStreamWAV
	if muted:
		_crossfade_t = 1.0
		prev_deck.stop()
		next_deck.stop()
		return

	if not had_prev or fade_dur <= 0.05:
		prev_deck.stop()
		next_deck.volume_db = bgm_target_db
		next_deck.play()
		_crossfade_t = 1.0
		_crossfade_dur = 0.2
	else:
		_crossfade_t = 0.0
		_crossfade_dur = maxf(0.15, fade_dur)
		next_deck.volume_db = -44.0
		next_deck.play()


func tick_bgm(delta: float) -> void:
	if muted or _crossfade_t >= 1.0:
		return
	_crossfade_t = minf(1.0, _crossfade_t + delta / maxf(0.15, _crossfade_dur))
	var in_deck: AudioStreamPlayer = _bgm_a if _active_deck == 0 else _bgm_b
	var out_deck: AudioStreamPlayer = _bgm_b if _active_deck == 0 else _bgm_a
	# Equal-power smooth crossfade in linear gain converted to dB
	var g_in: float = sin(_crossfade_t * PI * 0.5)
	var g_out: float = cos(_crossfade_t * PI * 0.5)
	in_deck.volume_db = bgm_target_db + linear_to_db(maxf(0.002, g_in))
	out_deck.volume_db = bgm_target_db + linear_to_db(maxf(0.002, g_out))
	if _crossfade_t >= 1.0:
		in_deck.volume_db = bgm_target_db
		out_deck.stop()


func set_muted(on: bool) -> void:
	muted = on
	if muted:
		_bgm_a.stop()
		_bgm_b.stop()
	elif _current_bgm != "" and _bgm_streams.has(_current_bgm):
		var cur_p: AudioStreamPlayer = _bgm_a if _active_deck == 0 else _bgm_b
		cur_p.stream = _bgm_streams[_current_bgm] as AudioStreamWAV
		cur_p.volume_db = bgm_target_db
		cur_p.play()
		_crossfade_t = 1.0


func cycle_manual_bgm() -> String:
	var idx: int = MANUAL_CYCLE.find(manual_bgm_track)
	manual_bgm_track = MANUAL_CYCLE[(idx + 1) % MANUAL_CYCLE.size()] if idx != -1 else "overworld"
	if manual_bgm_track == "":
		return "Tự động 15 bài (Menu/Làng/Ngày/Đêm/Hang/10 Boss) (" + get_current_bgm_title() + ")"
	return String(BGM_TITLES.get(manual_bgm_track, manual_bgm_track))


func get_current_bgm_title() -> String:
	var title: String = String(BGM_TITLES.get(_current_bgm, "Gió Sớm Thung Lũng Aether (Ngày)"))
	return (title + " (Tắt)") if muted else title
