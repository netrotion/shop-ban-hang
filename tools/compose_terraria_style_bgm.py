#!/usr/bin/env python3
"""
Terraria 1.4-Inspired Hybrid Electronic-Orchestral Stereo Soundtrack Engine
for Aetherfall: Terraria 3D2D (Godot 4.4 Forward+).

Synthesizes 7 full-length (33s-45s), 100% ORIGINAL, multi-section dynamic
44.1 kHz 16-bit True Stereo seamlessly tail-wrapped looping WAV tracks modeled
on Scott Lloyd Shelly's (Resonance Array) Terraria 1.4 composition & harmony craft:
  - Band-limited PolyBLEP Sawtooth & PWM oscillators (DA Hornet / Albino-3 vibe)
  - Vectorized STFT 4-pole Resonant Low-Pass Filter sweeps (time-varying cutoff + Q)
  - Signature Terraria Modular "Bleeps & Chirps" + Sample-and-Hold cave telemetry
  - Orchestral Pizzicato Strings, Symphonic Legato Strings, Brass Stabs & Timpani
  - 3-Formant Vowel Choir Ensemble (Ahh / Ohh / Ehh)
  - Acoustic Nylon Guitar/Harp, Crystal FM Marimba, Rhodes & Hybrid Drum Kit
  - Modal Mixture, Chromatic Mediants, Call-and-Response Counterpoint & Aetherfall Leitmotif!

Tracks baked to assets/audio/:
  1. bgm_title.wav        - "Khoi Dau Hanh Trinh Aether"  (96 BPM,  D Maj + Bb/C Mixture, 40.00s)
  2. bgm_town_day.wav     - "Thanh Dia Binh Yen"          (108 BPM, G Maj / Cm6 Warmth,   35.56s)
  3. bgm_overworld.wav    - "Gio Som Thao Nguyen Aether"  (136 BPM, D Maj + F/Bb Mediant, 42.35s)
  4. bgm_night.wav        - "Dem Tinh Van Co Dien"        (88 BPM,  E Aeolian/Phrygian,   43.64s)
  5. bgm_underground.wav  - "Mach Ngam Tinh The"          (114 BPM, G Dorian / Quartal,   33.68s)
  6. bgm_boss.wav         - "Cuong No Huyet Nguyet"       (156 BPM, D Phrygian Dom/Min,   36.92s)
  7. bgm_boss_empress.wav - "Thanh Chien Quang Tinh"      (170 BPM, C#m <-> E / C# Maj,   45.18s)
"""
from __future__ import annotations

import math
import time
import wave
from pathlib import Path
from typing import Sequence

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "assets" / "audio"
EXPORTS_DIR = ROOT / "exports"

SR = 44100


# ==============================================================================
# 1. PITCH, PANNING, POLYBLEP & VECTORIZED STFT RESONANT FILTER DSP
# ==============================================================================
def midi_to_hz(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def pan_gains(pan: float) -> tuple[float, float]:
    a = (max(-1.0, min(1.0, pan)) * 0.5 + 0.5) * (math.pi * 0.5)
    return math.cos(a), math.sin(a)


def add_stereo(buf: np.ndarray, start_s: float, sig_lr: np.ndarray, gain: float = 1.0) -> None:
    i0 = int(round(start_s * SR))
    if i0 >= len(buf) or len(sig_lr) == 0:
        return
    if i0 < 0:
        sig_lr = sig_lr[-i0:]
        i0 = 0
    n = min(len(sig_lr), len(buf) - i0)
    if n > 0:
        buf[i0 : i0 + n] += sig_lr[:n] * gain


def add_mono_panned(buf: np.ndarray, start_s: float, sig: np.ndarray, gain: float = 1.0, pan: float = 0.0) -> None:
    i0 = int(round(start_s * SR))
    if i0 >= len(buf) or len(sig) == 0:
        return
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    n = min(len(sig), len(buf) - i0)
    if n <= 0:
        return
    gl, gr = pan_gains(pan)
    s = sig[:n] * gain
    buf[i0 : i0 + n, 0] += s * gl
    buf[i0 : i0 + n, 1] += s * gr


def _lpf_fft(x: np.ndarray, cutoff_hz: float, order: float = 4.0) -> np.ndarray:
    n = len(x)
    if n < 8:
        return x
    freqs = np.fft.rfftfreq(n, d=1.0 / SR)
    resp = 1.0 / np.sqrt(1.0 + (freqs / max(40.0, cutoff_hz)) ** order)
    if x.ndim == 2:
        return np.fft.irfft(np.fft.rfft(x, axis=0) * resp[:, None], n=n, axis=0).astype(np.float32)
    return np.fft.irfft(np.fft.rfft(x) * resp, n=n).astype(np.float32)


def _hpf_fft(x: np.ndarray, cutoff_hz: float) -> np.ndarray:
    n = len(x)
    if n < 8:
        return x
    freqs = np.fft.rfftfreq(n, d=1.0 / SR)
    f_safe = np.maximum(freqs, 1.0)
    resp = 1.0 / np.sqrt(1.0 + (max(20.0, cutoff_hz) / f_safe) ** 4)
    resp[0] = 0.0
    if x.ndim == 2:
        return np.fft.irfft(np.fft.rfft(x, axis=0) * resp[:, None], n=n, axis=0).astype(np.float32)
    return np.fft.irfft(np.fft.rfft(x) * resp, n=n).astype(np.float32)


def _poly_blep(u: np.ndarray, dt: np.ndarray) -> np.ndarray:
    """Vectorized 2nd-order PolyBLEP residual for zero-aliasing analog saw/pulse edges."""
    out = np.zeros_like(u, dtype=np.float32)
    m1 = u < dt
    if np.any(m1):
        t1 = u[m1] / np.maximum(dt[m1], 1e-7)
        out[m1] = (t1 + t1 - t1 * t1 - 1.0).astype(np.float32)
    m2 = u > (1.0 - dt)
    if np.any(m2):
        t2 = (u[m2] - 1.0) / np.maximum(dt[m2], 1e-7)
        out[m2] = (t2 * t2 + t2 + t2 + 1.0).astype(np.float32)
    return out


def polyblep_saw(freq_hz: np.ndarray, phase0: float = 0.0) -> np.ndarray:
    dt = np.clip(freq_hz / float(SR), 1e-6, 0.45).astype(np.float32)
    u = ((np.cumsum(dt, dtype=np.float64) + phase0) % 1.0).astype(np.float32)
    return (2.0 * u - 1.0 - _poly_blep(u, dt)).astype(np.float32)


def polyblep_pwm(freq_hz: np.ndarray, duty: np.ndarray | float = 0.5, phase0: float = 0.0) -> np.ndarray:
    dt = np.clip(freq_hz / float(SR), 1e-6, 0.45).astype(np.float32)
    u = ((np.cumsum(dt, dtype=np.float64) + phase0) % 1.0).astype(np.float32)
    d = np.clip(duty, 0.08, 0.92).astype(np.float32) if isinstance(duty, np.ndarray) else np.float32(max(0.08, min(0.92, duty)))
    raw = np.where(u < d, 1.0, -1.0).astype(np.float32)
    u2 = (u - d) % 1.0
    return (raw + _poly_blep(u, dt) - _poly_blep(u2, dt)).astype(np.float32)


def apply_resonant_lpf_stft(
    sig: np.ndarray,
    cutoff_hz_track: np.ndarray,
    q_val: float = 2.2,
    win_n: int = 1024,
) -> np.ndarray:
    """
    Fast vectorized STFT Overlap-Add Time-Varying 4-Pole Resonant Low-Pass Filter (pure NumPy!).
    Emulates DA Hornet / Rob Papen Albino-3 analog filter sweeps with resonant Q hump at cutoff_hz(t).
    """
    is_stereo = sig.ndim == 2
    n = len(sig)
    hop = win_n // 2
    pad = win_n
    n_frames = max(1, (n + pad - win_n) // hop + 1)
    total_pad = (n_frames - 1) * hop + win_n
    hann = np.hanning(win_n).astype(np.float32)
    freqs = np.fft.rfftfreq(win_n, d=1.0 / SR).astype(np.float32)[None, :]  # (1, F)

    centers = np.clip(np.arange(n_frames) * hop, 0, len(cutoff_hz_track) - 1)
    fc = np.maximum(65.0, cutoff_hz_track[centers]).astype(np.float32)[:, None]  # (T, 1)
    r = freqs / fc
    q = max(0.72, float(q_val))
    # 2-pole resonant core + gentle 2-pole upper roll-off -> authentic 24dB/oct analog ladder slope
    h_res = 1.0 / np.sqrt((1.0 - r * r) ** 2 + (r / q) ** 2)
    h_roll = 1.0 / np.sqrt(1.0 + (r * 0.78) ** 4)
    H = np.minimum(h_res * h_roll, 3.6).astype(np.float32)

    idx_mat = np.arange(n_frames)[:, None] * hop + np.arange(win_n)[None, :]
    win_norm = np.zeros(total_pad, dtype=np.float32)
    np.add.at(win_norm, idx_mat, (hann * hann)[None, :])
    win_norm = np.maximum(win_norm, 1e-4)

    def _proc_1d(x1: np.ndarray) -> np.ndarray:
        xp = np.zeros(total_pad, dtype=np.float32)
        xp[:n] = x1
        frames = xp[idx_mat] * hann[None, :]
        Y = np.fft.irfft(np.fft.rfft(frames, axis=1) * H, n=win_n, axis=1).astype(np.float32) * hann[None, :]
        out_p = np.zeros(total_pad, dtype=np.float32)
        np.add.at(out_p, idx_mat, Y)
        return (out_p[:n] / win_norm[:n]).astype(np.float32)

    if is_stereo:
        return np.stack([_proc_1d(sig[:, 0]), _proc_1d(sig[:, 1])], axis=1)
    return _proc_1d(sig)


# ==============================================================================
# 2. TERRARIA 1.4 HYBRID INSTRUMENT VOICES (SYNTH + ORCHESTRA + ACOUSTIC)
# ==============================================================================
def synth_hornet_bass(
    midi: float,
    dur_s: float,
    vel: float = 1.0,
    cutoff_peak: float = 1450.0,
    res_q: float = 2.4,
    grit: float = 1.25,
) -> np.ndarray:
    """Signature Terraria resonant analog synth-bass (sub-locked PolyBLEP Saw+Pulse through snappy resonant LPF)."""
    rel_s = 0.045
    n = max(16, int(round((dur_s + rel_s) * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    f = midi_to_hz(midi)
    f_arr = np.full(n, f, dtype=np.float32)

    sub = np.sin(math.tau * f * t) * 0.56
    saw = polyblep_saw(f_arr, 0.1) * 0.52
    pls = polyblep_pwm(f_arr * 1.0025, 0.34, 0.4) * 0.32
    raw = saw + pls

    # Fast resonant filter pluck envelope per note (emulates DA Hornet / Albino-3 basslines!)
    fc_tr = 170.0 + (cutoff_peak - 170.0) * np.exp(-t * 14.5)
    filtered = apply_resonant_lpf_stft(raw, fc_tr, q_val=res_q, win_n=512)
    sig = np.tanh((sub + filtered * 0.72) * grit) * 0.84

    atk = np.minimum(1.0, t / 0.0045)
    hold_n = min(n, int(dur_s * SR))
    env = atk.copy()
    env[:hold_n] *= (0.72 + 0.28 * np.exp(-t[:hold_n] * 4.5))
    if hold_n < n:
        env[hold_n:] *= float(env[max(0, hold_n - 1)]) * np.linspace(1.0, 0.0, n - hold_n, dtype=np.float32)
    return (sig * env * vel).astype(np.float32)


def synth_terraria_bleep(
    midi: float,
    dur_s: float = 0.16,
    vel: float = 1.0,
    chirp_semi: float = 0.0,
    duty: float = 0.25,
) -> np.ndarray:
    """Iconic Scott Lloyd Shelly modular retro-modern 'bleep / bloop' chirp (crisp PolyBLEP pulse + resonant ping)."""
    n = max(16, int(round(dur_s * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    f0 = midi_to_hz(midi)
    if abs(chirp_semi) > 0.01:
        f_tr = f0 * (2.0 ** ((chirp_semi * np.exp(-t * 36.0)) / 12.0))
    else:
        f_tr = np.full(n, f0, dtype=np.float32)

    pls = polyblep_pwm(f_tr, duty)
    tri_core = np.sin(np.cumsum(f_tr / SR) * math.tau)
    raw = pls * 0.58 + tri_core * 0.42
    # Resonant bandpass/lowpass polish so bleeps feel lush & arcade-modern (never harsh 8-bit static!)
    raw = _lpf_fft(raw, min(8500.0, f0 * 5.2), order=4.0)
    atk = np.minimum(1.0, t / 0.003)
    env = atk * np.exp(-t * (6.2 / max(0.08, dur_s))) * (1.0 - np.linspace(0.0, 1.0, n, dtype=np.float32) ** 6)
    return (raw * env * (0.58 * vel)).astype(np.float32)


def synth_pizzicato_strings(midi: float, dur_s: float = 0.42, vel: float = 1.0) -> np.ndarray:
    """Bouncy orchestral pizzicato string section (3 detuned voices + woody cello/violin body resonance)."""
    n = max(16, int(round(dur_s * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    f0 = midi_to_hz(midi)
    rng = np.random.default_rng(int(midi * 131) + 17)
    sig = np.zeros(n, dtype=np.float32)

    for cents, w_v in ((-6.0, 0.34), (0.0, 0.42), (6.5, 0.34)):
        f = f0 * (2.0 ** (cents / 1200.0))
        for k in range(1, 8):
            if f * k > 7800.0:
                break
            dec = 4.6 + (k - 1) * 3.4
            amp = (1.0 / (k ** 1.15)) * (1.25 if k in (2, 3) else 1.0)
            sig += w_v * amp * np.sin(math.tau * f * k * t + k * 0.6) * np.exp(-t * dec)

    # Snappy finger-pluck transient
    pluck_n = min(n, int(0.016 * SR))
    pluck = _lpf_fft(rng.normal(0.0, 1.0, pluck_n).astype(np.float32), 2600.0) * np.exp(-t[:pluck_n] * 210.0) * 0.16
    sig[:pluck_n] += pluck
    atk = np.minimum(1.0, t / 0.0028)
    fade = 1.0 - np.linspace(0.0, 1.0, n, dtype=np.float32) ** 5
    return (sig * atk * fade * (0.64 * vel)).astype(np.float32)


def synth_formant_choir(
    chord_midis: Sequence[float],
    dur_s: float,
    vowel: str = "ahh",
    width: float = 0.85,
    attack_s: float = 0.48,
    release_s: float = 0.85,
) -> np.ndarray:
    """
    Lush 3-Formant Vowel Choir Ensemble ('ahh' / 'ohh' / 'ehh') in pure NumPy!
    Produces the ethereal, mythic Terraria 1.4 choral pad heard in Title, Space & Empress of Light.
    """
    formant_specs = {
        "ahh": ((720.0, 95.0, 1.00), (1120.0, 130.0, 0.72), (2480.0, 220.0, 0.30)),
        "ohh": ((440.0, 80.0, 1.00), (820.0, 110.0, 0.62), (2750.0, 240.0, 0.22)),
        "ehh": ((530.0, 85.0, 0.92), (1840.0, 150.0, 0.68), (2520.0, 220.0, 0.28)),
    }
    f_list = formant_specs.get(vowel, formant_specs["ahh"])

    n = max(32, int(round((dur_s + release_s) * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros((n, 2), dtype=np.float32)
    norm_n = 1.0 / max(1.0, math.sqrt(len(chord_midis)))

    for idx_m, m in enumerate(chord_midis):
        f_base = midi_to_hz(m)
        for v_i, (cents, pan) in enumerate(((-12.0, -width), (0.0, 0.0), (12.0, width))):
            vib = 1.0 + 0.0055 * np.sin(math.tau * (4.7 + 0.35 * v_i) * t + idx_m * 1.4 + v_i * 2.3)
            f_tr = (f_base * (2.0 ** (cents / 1200.0)) * vib).astype(np.float32)
            saw = polyblep_saw(f_tr, 0.17 * v_i + 0.09 * idx_m)
            gl, gr = pan_gains(pan * 0.88)
            out[:, 0] += saw * gl * (0.34 * norm_n)
            out[:, 1] += saw * gr * (0.34 * norm_n)

    # Shape stereo choir bus through parallel 3-Formant resonant peaks in FFT domain!
    freqs = np.fft.rfftfreq(n, d=1.0 / SR).astype(np.float32)
    f_resp = np.zeros_like(freqs)
    for f_ctr, bw, gain_f in f_list:
        f_resp += gain_f / np.sqrt(1.0 + ((freqs - f_ctr) / bw) ** 2)
    # Keep warm fundamental support + smooth silky treble cap
    f_resp = (f_resp + 0.14) / np.sqrt(1.0 + (freqs / 4600.0) ** 4)
    for ch in range(2):
        out[:, ch] = np.fft.irfft(np.fft.rfft(out[:, ch]) * f_resp, n=n).astype(np.float32)

    atk_n = max(1, min(n, int(attack_s * SR)))
    hold_n = max(1, min(n, int(dur_s * SR)))
    env = np.ones(n, dtype=np.float32)
    env[:atk_n] = 0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, atk_n, dtype=np.float32))
    if hold_n < n:
        env[hold_n:] = (0.5 + 0.5 * np.cos(np.linspace(0.0, math.pi, n - hold_n, dtype=np.float32))) ** 1.35
    out *= env[:, None] * 0.58
    return out


def synth_analog_pad(
    chord_midis: Sequence[float],
    dur_s: float,
    cutoff_start: float = 900.0,
    cutoff_end: float = 2200.0,
    res_q: float = 1.65,
    width: float = 0.82,
    attack_s: float = 0.38,
    release_s: float = 0.72,
) -> np.ndarray:
    """Rob Papen Albino-3 inspired sweeping analog stereo pad (detuned PolyBLEP Saw+PWM + resonant STFT sweep)."""
    n = max(32, int(round((dur_s + release_s) * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros((n, 2), dtype=np.float32)
    norm_n = 1.0 / max(1.0, math.sqrt(len(chord_midis)))

    for idx_m, m in enumerate(chord_midis):
        f_base = midi_to_hz(m)
        for v_i, (cents, pan) in enumerate(((-10.5, -width), (0.0, 0.0), (10.5, width))):
            f_tr = np.full(n, f_base * (2.0 ** (cents / 1200.0)), dtype=np.float32)
            duty_tr = (0.50 + 0.24 * np.sin(math.tau * (0.42 + 0.08 * v_i) * t + idx_m * 0.9)).astype(np.float32)
            sig = polyblep_saw(f_tr, 0.13 * idx_m) * 0.55 + polyblep_pwm(f_tr, duty_tr, 0.31 * v_i) * 0.45
            gl, gr = pan_gains(pan * 0.85)
            out[:, 0] += sig * gl * (0.30 * norm_n)
            out[:, 1] += sig * gr * (0.30 * norm_n)

    fc_tr = np.linspace(cutoff_start, cutoff_end, n, dtype=np.float32)
    out = apply_resonant_lpf_stft(out, fc_tr, q_val=res_q, win_n=1024)

    atk_n = max(1, min(n, int(attack_s * SR)))
    hold_n = max(1, min(n, int(dur_s * SR)))
    env = np.ones(n, dtype=np.float32)
    env[:atk_n] = 0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, atk_n, dtype=np.float32))
    if hold_n < n:
        env[hold_n:] = (0.5 + 0.5 * np.cos(np.linspace(0.0, math.pi, n - hold_n, dtype=np.float32))) ** 1.4
    out *= env[:, None] * 0.52
    return out


def synth_crystal_bell(midi: float, dur_s: float = 0.68, vel: float = 1.0) -> np.ndarray:
    """FM Crystal Marimba / Celesta pluck (glassy 2:1 FM transient settling into pure shimmering bell)."""
    n = max(16, int(round(dur_s * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    f = midi_to_hz(midi)
    mod_idx = (1.65 * np.exp(-t * 16.0) + 0.15 * np.exp(-t * 3.0)) * (0.65 + 0.35 * vel)
    car = np.sin(math.tau * f * t + mod_idx * np.sin(math.tau * (f * 2.0) * t))
    shimmer = 0.20 * np.sin(math.tau * (f * 3.0) * t + 0.4) * np.exp(-t * 9.0)
    body = 0.26 * np.sin(math.tau * f * t) * np.exp(-t * 2.8)
    atk = np.minimum(1.0, t / 0.004)
    env = atk * np.exp(-t * 4.4) * (1.0 - np.linspace(0.0, 1.0, n, dtype=np.float32) ** 8)
    return ((car * 0.66 + shimmer + body) * env * vel).astype(np.float32)


def synth_nylon_harp(midi: float, dur_s: float = 0.90, vel: float = 1.0) -> np.ndarray:
    """Warm acoustic plucked guitar / harp with natural harmonic string damping."""
    n = max(16, int(round(dur_s * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    f = midi_to_hz(midi)
    sig = np.zeros(n, dtype=np.float32)
    for k in range(1, 9):
        if f * k > 9500.0:
            break
        amp = (1.0 / (k ** 1.18)) * (1.0 if k != 4 else 0.55)
        dec = 1.7 + (k - 1) * 1.5
        sig += amp * np.sin(math.tau * f * k * t + k * 0.35) * np.exp(-t * dec)
    atk = np.minimum(1.0, t / 0.0032)
    fade = 1.0 - np.linspace(0.0, 1.0, n, dtype=np.float32) ** 6
    return (sig * atk * fade * (0.58 * vel)).astype(np.float32)


def synth_rhodes_chord(chord_midis: Sequence[float], dur_s: float, vel: float = 0.82) -> np.ndarray:
    """Warm stereo Rhodes electric piano with gentle stereo panning tremolo."""
    rel_s = 0.42
    n = max(16, int(round((dur_s + rel_s) * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros((n, 2), dtype=np.float32)
    trem_l = 0.88 + 0.12 * np.sin(math.tau * 3.0 * t)
    trem_r = 0.88 + 0.12 * np.sin(math.tau * 3.0 * t + math.pi * 0.65)
    norm_n = 1.0 / max(1.0, math.sqrt(len(chord_midis)))

    for idx, m in enumerate(chord_midis):
        f = midi_to_hz(m)
        tine = 0.22 * np.sin(math.tau * f * 7.0 * t) * np.exp(-t * 23.0) if f * 7.0 < 10500.0 else 0.0
        tone = (
            np.sin(math.tau * f * t) * np.exp(-t * 1.5)
            + 0.30 * np.sin(math.tau * f * 2.0 * t) * np.exp(-t * 3.6)
            + 0.10 * np.sin(math.tau * f * 3.0 * t) * np.exp(-t * 6.8)
            + tine
        )
        atk = np.minimum(1.0, t / 0.008)
        hold_n = min(n, int(dur_s * SR))
        rel_env = np.ones(n, dtype=np.float32)
        if hold_n < n:
            rel_env[hold_n:] = np.linspace(1.0, 0.0, n - hold_n, dtype=np.float32) ** 1.6
        pan = -0.35 + (idx / max(1, len(chord_midis) - 1)) * 0.70
        gl, gr = pan_gains(pan)
        v = tone * atk * rel_env * (0.44 * norm_n * vel)
        out[:, 0] += v * gl * trem_l
        out[:, 1] += v * gr * trem_r
    return out


def synth_spiccato_brass_strings(chord_midis: Sequence[float], dur_s: float, vel: float = 1.0) -> np.ndarray:
    """EastWest QLSO-style stereo symphonic brass & string stabs with bright horn bite."""
    rel_s = 0.22
    n = max(16, int(round((dur_s + rel_s) * SR)))
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros((n, 2), dtype=np.float32)
    atk = np.minimum(1.0, t / 0.016)
    hold_n = min(n, int(dur_s * SR))
    env = atk.copy()
    if hold_n < n:
        env[hold_n:] = np.linspace(1.0, 0.0, n - hold_n, dtype=np.float32) ** 1.5
    norm_n = 1.0 / max(1.0, math.sqrt(len(chord_midis)))

    for m in chord_midis:
        f0 = midi_to_hz(m)
        for cents, pan in ((-11.5, -0.72), (0.0, 0.0), (11.5, 0.72)):
            f_tr = np.full(n, f0 * (2.0 ** (cents / 1200.0)), dtype=np.float32)
            saw = polyblep_saw(f_tr, 0.19)
            saw = _lpf_fft(saw, 4400.0, order=4.0)
            gl, gr = pan_gains(pan)
            w = np.tanh(saw * 1.25) * (0.28 * norm_n * vel)
            out[:, 0] += w * gl
            out[:, 1] += w * gr
    out *= env[:, None]
    return out


def synth_timpani(midi: float, vel: float = 1.0) -> np.ndarray:
    """Orchestral resonant kettledrum boom for epic Boss & Title accents."""
    n = int(0.68 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f0 = midi_to_hz(midi)
    f_tr = f0 * (1.0 + 0.14 * np.exp(-t * 28.0))
    ph = np.cumsum(f_tr / SR) * math.tau
    sig = (
        0.72 * np.sin(ph) * np.exp(-t * 4.4)
        + 0.28 * np.sin(ph * 1.50) * np.exp(-t * 7.8)
        + 0.14 * np.sin(ph * 2.02) * np.exp(-t * 12.5)
    )
    atk = np.minimum(1.0, t / 0.005)
    return (np.tanh(sig * 1.3) * atk * (0.78 * vel)).astype(np.float32)


def render_expressive_lead(
    events: Sequence[tuple[float, float, float, float]],
    total_len: int,
    style: str = "pwm_lead",
    pan: float = 0.0,
) -> np.ndarray:
    """
    Continuous monophonic expressive lead renderer with smooth portamento glide & delayed vibrato.
    Styles:
      - 'pwm_lead'     : Crisp Terraria Overworld analog PWM + Saw resonant lead
      - 'woodwind'     : Warm acoustic Town / Title flute-oboe hybrid
      - 'nocturnal'    : Ethereal Starlight glass-ocarina & solo violin hybrid
      - 'cave_synth'   : Mysterious resonant Underground clarinet-synth
      - 'boss_lead'    : Aggressive dual-detuned Hornet Saw+PWM Boss 1/2 lead
      - 'empress_lead' : Soaring 1.4 Empress-style bright harmonic synth-violin lead
    """
    out = np.zeros((total_len, 2), dtype=np.float32)
    if not events:
        return out

    freq_track = np.full(total_len, midi_to_hz(events[0][2]), dtype=np.float32)
    amp_track = np.zeros(total_len, dtype=np.float32)
    vib_depth_track = np.zeros(total_len, dtype=np.float32)
    chiff_track = np.zeros(total_len, dtype=np.float32)

    prev_end_i = -999999
    prev_hz = midi_to_hz(events[0][2])
    rng = np.random.default_rng(7711)

    for start_s, dur_s, midi_n, vel in events:
        i0 = max(0, int(round(start_s * SR)))
        rel_s = 0.22 if style == "nocturnal" else 0.13
        n_hold = max(1, int(round(dur_s * SR)))
        n_tot = min(total_len - i0, max(1, int(round((dur_s + rel_s) * SR))))
        if i0 >= total_len or n_tot <= 0:
            continue
        hz = midi_to_hz(midi_n)
        t_loc = np.arange(n_tot, dtype=np.float32) / SR

        is_legato = (i0 - prev_end_i) <= int(0.065 * SR)
        if is_legato and abs(hz - prev_hz) > 0.5:
            glide_t = 0.020 if style in ("boss_lead", "empress_lead", "pwm_lead") else 0.036
            freq_seg = hz + (prev_hz - hz) * np.exp(-t_loc / glide_t)
        else:
            freq_seg = np.full(n_tot, hz, dtype=np.float32)

        freq_track[i0 : i0 + n_tot] = freq_seg
        if i0 + n_tot < total_len:
            freq_track[i0 + n_tot :] = hz

        atk_s = 0.014 if style in ("boss_lead", "empress_lead", "pwm_lead") else (0.042 if style == "nocturnal" else 0.026)
        env = np.minimum(1.0, t_loc / atk_s)
        n_h = min(n_tot, n_hold)
        if n_h < n_tot:
            env[n_h:] *= np.linspace(float(env[max(0, n_h - 1)]), 0.0, n_tot - n_h, dtype=np.float32) ** 1.4
        amp_track[i0 : i0 + n_tot] = np.maximum(amp_track[i0 : i0 + n_tot], env * vel)

        vib_delay = 0.12 if style in ("boss_lead", "empress_lead") else 0.17
        v_max = 0.0088 if style in ("boss_lead", "empress_lead") else 0.0062
        vib_depth_track[i0 : i0 + n_tot] = np.clip((t_loc - vib_delay) / 0.20, 0.0, 1.0) * v_max

        if style in ("woodwind", "nocturnal") and not is_legato:
            cn = min(n_tot, int(0.030 * SR))
            chiff_track[i0 : i0 + cn] += np.exp(-t_loc[:cn] * 95.0) * (0.042 * vel)

        prev_end_i = i0 + n_h
        prev_hz = hz

    t_all = np.arange(total_len, dtype=np.float32) / SR
    vib_hz = 6.0 if style in ("boss_lead", "empress_lead") else 5.3
    inst_hz = (freq_track * (1.0 + vib_depth_track * np.sin(math.tau * vib_hz * t_all))).astype(np.float32)
    ph = (np.cumsum(inst_hz / SR, dtype=np.float64) * math.tau).astype(np.float32)

    if style == "pwm_lead":
        # Signature Terraria Overworld crisp PWM + warm Saw dual synth lead!
        duty = (0.34 + 0.18 * np.sin(math.tau * 2.2 * t_all)).astype(np.float32)
        s_l = polyblep_pwm(inst_hz * 0.9975, duty, 0.0) * 0.58 + polyblep_saw(inst_hz, 0.2) * 0.42
        s_r = polyblep_pwm(inst_hz * 1.0025, 1.0 - duty, 0.3) * 0.58 + polyblep_saw(inst_hz * 1.001, 0.5) * 0.42
        s_l = _lpf_fft(s_l, 4200.0, order=4.0)
        s_r = _lpf_fft(s_r, 4200.0, order=4.0)
        gl, gr = pan_gains(pan)
        out[:, 0] = (s_l * 0.72 + s_r * 0.28) * amp_track * 0.44 * gl
        out[:, 1] = (s_r * 0.72 + s_l * 0.28) * amp_track * 0.44 * gr
    elif style == "woodwind":
        raw = (
            1.00 * np.sin(ph)
            + 0.44 * np.sin(2.0 * ph + 0.25)
            + 0.26 * np.sin(3.0 * ph + 0.5)
            + 0.11 * np.sin(4.0 * ph + 0.8)
            + 0.05 * np.sin(5.0 * ph)
        )
        breath = _lpf_fft(rng.normal(0.0, 1.0, total_len).astype(np.float32), 3400.0) * chiff_track
        sig_m = (raw * 0.54 + breath) * amp_track
        gl, gr = pan_gains(pan)
        out[:, 0] = sig_m * gl
        out[:, 1] = sig_m * gr
    elif style == "nocturnal":
        raw = np.sin(ph) + 0.30 * np.sin(2.0 * ph + 0.15) + 0.14 * np.sin(3.0 * ph + 0.6) + 0.07 * np.sin(4.0 * ph)
        breath = _lpf_fft(rng.normal(0.0, 1.0, total_len).astype(np.float32), 2700.0) * chiff_track
        sig_m = (raw * 0.56 + breath) * amp_track
        gl, gr = pan_gains(pan)
        out[:, 0] = sig_m * gl
        out[:, 1] = sig_m * gr
    elif style == "cave_synth":
        duty = (0.28 + 0.14 * np.sin(math.tau * 1.4 * t_all)).astype(np.float32)
        s1 = _lpf_fft(polyblep_pwm(inst_hz, duty), 2600.0)
        s2 = _lpf_fft(polyblep_saw(inst_hz * 1.004), 2200.0)
        out[:, 0] = (s1 * 0.42 + s2 * 0.20) * amp_track * 0.65
        out[:, 1] = (s2 * 0.42 + s1 * 0.20) * amp_track * 0.65
    elif style == "boss_lead":
        # Aggressive dual-detuned distorted Hornet/Albino Saw+PWM Boss 1/2 lead!
        duty = (0.24 + 0.16 * np.sin(math.tau * 3.1 * t_all)).astype(np.float32)
        sl = polyblep_saw(inst_hz * 0.9955) * 0.60 + polyblep_pwm(inst_hz * 0.998, duty) * 0.48
        sr = polyblep_saw(inst_hz * 1.0045) * 0.60 + polyblep_pwm(inst_hz * 1.002, 1.0 - duty) * 0.48
        sl = np.tanh(_lpf_fft(sl, 5600.0) * 1.85) * 0.44
        sr = np.tanh(_lpf_fft(sr, 5600.0) * 1.85) * 0.44
        out[:, 0] = sl * amp_track
        out[:, 1] = sr * amp_track
    else:  # 'empress_lead' — Radiant soaring symphonic violin + crystalline unison saw lead!
        sl = polyblep_saw(inst_hz * 0.9965) * 0.50 + polyblep_saw(inst_hz * 2.0, 0.2) * 0.22 + np.sin(ph) * 0.35
        sr = polyblep_saw(inst_hz * 1.0035) * 0.50 + polyblep_saw(inst_hz * 2.002, 0.6) * 0.22 + np.sin(ph) * 0.35
        sl = _lpf_fft(np.tanh(sl * 1.30), 6800.0) * 0.44
        sr = _lpf_fft(np.tanh(sr * 1.30), 6800.0) * 0.44
        out[:, 0] = sl * amp_track
        out[:, 1] = sr * amp_track

    return out


# ==============================================================================
# 3. HYBRID ACOUSTIC-ELECTRONIC DRUM KIT
# ==============================================================================
_DRUM_CACHE: dict[tuple[str, int], np.ndarray] = {}


def _get_drum_sample(kind: str, seed: int = 101) -> np.ndarray:
    key = (kind, seed)
    if key in _DRUM_CACHE:
        return _DRUM_CACHE[key]
    rng = np.random.default_rng(seed)

    if kind == "kick":
        n = int(0.30 * SR)
        t = np.arange(n, dtype=np.float32) / SR
        f = 45.0 + 118.0 * np.exp(-t * 42.0)
        body = np.sin(np.cumsum(f / SR) * math.tau) * np.exp(-t * 13.0)
        click = np.sin(math.tau * 1050.0 * t) * np.exp(-t * 175.0) * 0.24
        sig = np.tanh((body + click) * 1.40) * 0.92
        sig[:14] *= np.linspace(0.0, 1.0, 14, dtype=np.float32)
    elif kind == "snare":
        n = int(0.24 * SR)
        t = np.arange(n, dtype=np.float32) / SR
        f = 138.0 + 68.0 * np.exp(-t * 48.0)
        shell = np.sin(np.cumsum(f / SR) * math.tau) * np.exp(-t * 22.0) * 0.62
        wire = rng.normal(0.0, 1.0, n).astype(np.float32)
        wire = (_lpf_fft(wire, 7600.0) - _lpf_fft(wire, 950.0)) * np.exp(-t * 17.0) * 0.76
        sig = np.tanh((shell + wire) * 1.28) * 0.86
        sig[:12] *= np.linspace(0.0, 1.0, 12, dtype=np.float32)
    elif kind == "rim":
        n = int(0.09 * SR)
        t = np.arange(n, dtype=np.float32) / SR
        sig = (
            0.55 * np.sin(math.tau * 440.0 * t) * np.exp(-t * 58.0)
            + 0.45 * np.sin(math.tau * 880.0 * t) * np.exp(-t * 85.0)
            + 0.22 * np.sin(math.tau * 1680.0 * t) * np.exp(-t * 140.0)
        ).astype(np.float32)
        sig[:10] *= np.linspace(0.0, 1.0, 10, dtype=np.float32)
    elif kind in ("hat_c", "hat_o", "shaker"):
        dur = 0.052 if kind == "hat_c" else (0.24 if kind == "hat_o" else 0.072)
        n = int(dur * SR)
        t = np.arange(n, dtype=np.float32) / SR
        if kind == "shaker":
            raw = rng.normal(0.0, 1.0, n).astype(np.float32)
            raw = _lpf_fft(raw, 9800.0) - _lpf_fft(raw, 3600.0)
            sig = (raw * np.minimum(1.0, t / 0.014) * np.exp(-t * 36.0) * 0.46).astype(np.float32)
        else:
            metal = sum(np.sin(math.tau * 3850.0 * r * t + r * 2.1) for r in (1.0, 1.34, 1.67, 1.98, 2.51, 3.18))
            air = rng.normal(0.0, 1.0, n).astype(np.float32)
            air = _lpf_fft(air, 11800.0) - _lpf_fft(air, 5200.0)
            dec = 56.0 if kind == "hat_c" else 11.5
            sig = ((metal * 0.07 + air * 0.38) * np.exp(-t * dec)).astype(np.float32)
            sig[:10] *= np.linspace(0.0, 1.0, 10, dtype=np.float32)
    elif kind == "tom":
        n = int(0.30 * SR)
        t = np.arange(n, dtype=np.float32) / SR
        f = 84.0 + 52.0 * np.exp(-t * 22.0)
        sig = (np.sin(np.cumsum(f / SR) * math.tau) * np.exp(-t * 10.5) * 0.78).astype(np.float32)
        sig[:14] *= np.linspace(0.0, 1.0, 14, dtype=np.float32)
    else:  # crash_swell
        n = int(1.65 * SR)
        t = np.arange(n, dtype=np.float32) / SR
        raw = rng.normal(0.0, 1.0, n).astype(np.float32)
        raw = _lpf_fft(raw, 10800.0) - _lpf_fft(raw, 2800.0)
        shimmer = sum(np.sin(math.tau * fc * t) for fc in (2420.0, 3290.0, 4410.0, 5870.0)) * 0.04
        sig = ((raw * 0.42 + shimmer) * np.minimum(1.0, t / 0.025) * np.exp(-t * 2.4)).astype(np.float32)

    _DRUM_CACHE[key] = sig
    return sig


def mix_drum(buf: np.ndarray, start_s: float, kind: str, vel: float = 1.0, pan: float = 0.0, seed: int = 101) -> None:
    add_mono_panned(buf, start_s, _get_drum_sample(kind, seed), gain=vel, pan=pan)


# ==============================================================================
# 4. STUDIO STEREO EFFECTS (PING-PONG DELAY + FFT HALL REVERB + SEAMLESS WRAP)
# ==============================================================================
def apply_ping_pong_delay(bus: np.ndarray, delay_s: float, feedback: float = 0.32, wet: float = 0.34) -> np.ndarray:
    d_n = max(1, int(round(delay_s * SR)))
    n = len(bus)
    out = np.zeros_like(bus)
    tap = bus.copy()
    gain = wet
    for bounce in range(6):
        shift = d_n * (bounce + 1)
        if shift >= n or gain < 0.004:
            break
        tap = _lpf_fft(tap, max(1500.0, 5200.0 - bounce * 680.0))
        if bounce % 2 == 0:
            out[shift:, 0] += tap[: n - shift, 1] * gain
            out[shift:, 1] += tap[: n - shift, 0] * (gain * 0.85)
        else:
            out[shift:, 0] += tap[: n - shift, 0] * (gain * 0.85)
            out[shift:, 1] += tap[: n - shift, 1] * gain
        gain *= feedback
    return out


def apply_studio_hall_reverb(send_bus: np.ndarray, rt60_s: float = 1.9, wet: float = 0.30, seed: int = 42) -> np.ndarray:
    ir_len = int(round(min(2.7, rt60_s * 1.15) * SR))
    t = np.arange(ir_len, dtype=np.float32) / SR
    rng = np.random.default_rng(seed)
    ir = np.zeros((ir_len, 2), dtype=np.float32)
    pre_n = int(0.018 * SR)
    for er_ms, er_g, er_p in ((13.8, 0.42, -0.62), (22.4, 0.36, 0.56), (34.1, 0.28, -0.42), (48.0, 0.22, 0.65), (62.5, 0.16, -0.26)):
        idx = int(er_ms * 0.001 * SR)
        if idx < ir_len:
            gl, gr = pan_gains(er_p)
            ir[idx, 0] += er_g * gl
            ir[idx, 1] += er_g * gr

    env_lo = np.exp(-6.91 * np.maximum(0.0, t - 0.018) / rt60_s)
    env_hi = np.exp(-6.91 * np.maximum(0.0, t - 0.018) / (rt60_s * 0.48))
    env_lo[:pre_n] = 0.0
    env_hi[:pre_n] = 0.0
    fade_in = np.clip((t - 0.018) / 0.035, 0.0, 1.0)
    for ch in range(2):
        n_raw = rng.normal(0.0, 1.0, ir_len).astype(np.float32)
        tail_lo = _lpf_fft(n_raw, 2100.0) * env_lo * fade_in
        tail_hi = (_lpf_fft(n_raw, 6400.0) - _lpf_fft(n_raw, 2100.0)) * env_hi * fade_in * 0.46
        ir[:, ch] += (tail_lo + tail_hi) * 0.042

    ir_energy = float(np.sqrt(np.mean(np.sum(ir * ir, axis=0))))
    if ir_energy > 1e-6:
        ir /= ir_energy

    n_sig = len(send_bus)
    fft_n = 1 << int(math.ceil(math.log2(n_sig + ir_len)))
    out = np.zeros((n_sig, 2), dtype=np.float32)
    for ch in range(2):
        conv = np.fft.irfft(np.fft.rfft(send_bus[:, ch], n=fft_n) * np.fft.rfft(ir[:, ch], n=fft_n), n=fft_n)[:n_sig]
        out[:, ch] = conv.astype(np.float32) * wet
    return out


def master_and_wrap_loop(
    dry_mix: np.ndarray,
    delay_send: np.ndarray,
    reverb_send: np.ndarray,
    loop_samples: int,
    bpm: float,
    reverb_rt60: float,
    reverb_wet: float,
    delay_wet: float,
    target_rms: float,
    seed: int,
) -> np.ndarray:
    dotted_8th = 0.75 * (60.0 / bpm)
    delayed = apply_ping_pong_delay(delay_send, dotted_8th, feedback=0.31, wet=delay_wet)
    reverbed = apply_studio_hall_reverb(reverb_send + delayed * 0.42, rt60_s=reverb_rt60, wet=reverb_wet, seed=seed)

    full = dry_mix + delayed + reverbed
    out = full[:loop_samples].copy()
    tail_n = len(full) - loop_samples
    if tail_n > 0:
        pos = 0
        while pos < tail_n:
            chunk = min(loop_samples, tail_n - pos)
            out[:chunk] += full[loop_samples + pos : loop_samples + pos + chunk]
            pos += chunk

    # Clean sub-28Hz rumble removal + gentle musical mastering (preserves dynamic breathing!)
    out = _hpf_fft(out, 28.0)
    out -= np.mean(out, axis=0, keepdims=True)
    rms_pre = float(np.sqrt(np.mean(out * out))) + 1e-8
    out *= target_rms / rms_pre
    out = np.tanh(out * 1.12) / math.tanh(1.12)
    peak = float(np.max(np.abs(out))) + 1e-8
    if peak > 0.89:
        out *= 0.89 / peak
    if float(np.max(np.abs(out[0] - out[-1]))) > 0.0035:
        m = int(0.003 * SR)
        mid = 0.5 * (out[0] + out[-1])
        w = np.linspace(0.0, 1.0, m, dtype=np.float32)[:, None]
        out[:m] = mid * (1.0 - w) + out[:m] * w
        out[-m:] = out[-m:] * (1.0 - w) + mid * w
    return out.astype(np.float32)


def save_stereo_wav(stereo: np.ndarray, out_path: Path) -> dict[str, float]:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(stereo * 32767.0, -32768.0, 32767.0).astype("<i2")
    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    peak = float(np.max(np.abs(stereo)))
    rms = float(np.sqrt(np.mean(stereo * stereo)))
    loop_jump = float(np.max(np.abs(stereo[0] - stereo[-1])))
    dur_s = len(stereo) / float(SR)

    # Dynamic section contrast metric (2.0s windows -> proves genuine musical breathing, not flat brick-wall!)
    win_n = SR * 2
    win_rms = [
        float(np.sqrt(np.mean(stereo[i : i + win_n] ** 2))) + 1e-6
        for i in range(0, len(stereo) - win_n, win_n)
    ]
    dyn_contrast = max(win_rms) / max(1e-5, min(win_rms))
    # True stereo decorrelation check (L != R)
    l_ch = stereo[:, 0]
    r_ch = stereo[:, 1]
    stereo_corr = float(np.dot(l_ch, r_ch) / (np.linalg.norm(l_ch) * np.linalg.norm(r_ch) + 1e-8))

    assert np.all(np.isfinite(stereo)), f"Non-finite audio samples in {out_path.name}"
    assert dur_s >= 32.0, f"Track too short ({dur_s:.2f}s): {out_path.name}"
    assert 0.60 <= peak <= 0.92, f"Peak out of headroom ({peak:.3f}): {out_path.name}"
    assert 0.10 <= rms <= 0.22, f"RMS out of balanced range ({rms:.3f}): {out_path.name}"
    assert dyn_contrast >= 1.20, f"Flat brick-wall dynamics ({dyn_contrast:.2f}x): {out_path.name}"
    assert stereo_corr < 0.96, f"Mono-like stereo correlation ({stereo_corr:.3f}): {out_path.name}"
    assert loop_jump < 0.005, f"Loop discontinuity too high ({loop_jump:.5f}): {out_path.name}"
    return {
        "dur_s": dur_s,
        "peak": peak,
        "rms": rms,
        "dyn_contrast": dyn_contrast,
        "stereo_corr": stereo_corr,
        "loop_jump": loop_jump,
    }


# ==============================================================================
# 5. SEVEN 100% ORIGINAL TERRARIA 1.4-STYLE SOUNDTRACK COMPOSITIONS
# ==============================================================================
def compose_title_journey() -> tuple[np.ndarray, dict]:
    """
    Track 1: "Khởi Đầu Hành Trình Aether" (Title Screen / Main Menu — Journey's Beginning Vibe)
    96 BPM | 16 Bars (40.00s) | D Major + Bbmaj7 / Cadd9 Modal Mixture
    Introduces the signature 6-note Aetherfall Leitmotif (D-F#-A-G-F#-E-D)!
    Dynamic Arc:
      Bars 0-3  : Sparse Cosmic Choir + Harp + Nostalgic Terraria Modular Bleep motif
      Bars 4-11 : Bouncy Pizzicato Strings + Warm Hornet Bass + Singing Woodwind Leitmotif
      Bars 12-15: Grand Symphonic Strings & Brass Modal-Mixture Swell (Bbmaj7 -> C6 -> A7) -> Seamless Resolve!
    """
    bpm = 96.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 16
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(4.2 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    # D Major with classic Shelly modal-mixture lifts (Bbmaj7, Cadd9, Gm6!)
    chords = [
        # (bass, choir_pad, arp_notes, vowel)
        (38, [50, 57, 62, 66, 69], [62, 66, 69, 74, 78, 74, 69, 66], "ohh"),  # 0: Dmaj9
        (45, [52, 57, 61, 64, 69], [64, 69, 73, 76, 81, 76, 73, 69], "ahh"),  # 1: Aadd9
        (47, [50, 54, 59, 62, 66], [62, 66, 71, 74, 78, 74, 71, 66], "ohh"),  # 2: Bm7
        (43, [50, 55, 59, 62, 66], [62, 67, 71, 74, 78, 74, 71, 67], "ahh"),  # 3: Gmaj7
        # Section A (Bars 4..11): Wondrous Awakening + Pizzicato Groove
        (38, [50, 57, 62, 66, 69], [62, 66, 69, 74, 78, 74, 69, 66], "ahh"),  # 4: Dmaj9
        (41, [53, 57, 60, 64, 69], [65, 69, 72, 76, 81, 76, 72, 69], "ehh"),  # 5: Fmaj7 (chromatic mediant!)
        (43, [50, 55, 59, 62, 67], [67, 71, 74, 79, 81, 79, 74, 71], "ahh"),  # 6: G6
        (45, [52, 57, 62, 64, 67], [64, 69, 74, 76, 79, 76, 73, 69], "ohh"),  # 7: A9sus4 -> A
        (47, [50, 54, 59, 62, 69], [66, 71, 74, 78, 81, 78, 74, 71], "ahh"),  # 8: Bm9
        (42, [49, 54, 57, 61, 64], [66, 69, 73, 76, 81, 76, 73, 69], "ohh"),  # 9: F#m7
        (43, [50, 55, 59, 62, 66], [67, 71, 74, 78, 83, 78, 74, 71], "ahh"),  # 10: Gmaj9
        (45, [52, 57, 61, 64, 69], [69, 73, 76, 81, 83, 81, 76, 73], "ahh"),  # 11: Aadd9
        # Section B (Bars 12..15): Grand Modal-Mixture Horizon Climax!
        (46, [53, 58, 62, 65, 69], [65, 70, 74, 77, 81, 77, 74, 70], "ahh"),  # 12: Bbmaj7 (borrowed bVI!)
        (48, [55, 60, 64, 67, 71], [67, 72, 76, 79, 83, 79, 76, 72], "ahh"),  # 13: Cmaj9 (borrowed bVII!)
        (43, [50, 55, 58, 62, 64], [67, 70, 74, 76, 79, 76, 74, 70], "ohh"),  # 14: Gm6 (bittersweet iv!)
        (45, [52, 57, 62, 64, 67], [69, 74, 76, 79, 81, 76, 73, 69], "ahh"),  # 15: A7sus4 -> D
    ]

    for b_i, (bass_m, pad_v, arp_ns, vow) in enumerate(chords):
        t0 = b_i * bar
        dyn = 0.62 if b_i < 4 else (0.88 if b_i < 12 else 1.08)

        # 1. Ethereal 3-Formant Vowel Choir Pad
        ch_sig = synth_formant_choir(pad_v, bar, vowel=vow, width=0.86, attack_s=0.52, release_s=0.95)
        add_stereo(dry, t0, ch_sig, 0.24 * dyn)
        add_stereo(rev_send, t0, ch_sig, 0.34 * dyn)

        # 2. Acoustic Nylon Harp Arpeggio
        for step in range(8):
            st_t = t0 + step * (beat * 0.5)
            pan_h = -0.62 + (step / 7.0) * 1.24
            h_sig = synth_nylon_harp(arp_ns[step % len(arp_ns)], dur_s=1.05, vel=(0.82 if step % 2 == 0 else 0.58) * dyn)
            add_mono_panned(dry, st_t, h_sig, 0.20, pan_h * 0.8)
            add_mono_panned(dly_send, st_t, h_sig, 0.16, pan_h)
            add_mono_panned(rev_send, st_t, h_sig, 0.22, pan_h)

        # 3. Nostalgic Terraria High-Register Modular Bleep Stars (gentle sparkle in Intro & Climax!)
        bleep_steps = (1.5, 3.25) if b_i < 4 else (0.75, 2.25, 3.5)
        for bi_k, bo in enumerate(bleep_steps):
            bm = arp_ns[(bi_k * 2 + 3) % len(arp_ns)] + 12
            bl = synth_terraria_bleep(bm, dur_s=0.18, vel=0.52 * dyn, chirp_semi=0.35 if bi_k == 0 else 0.0, duty=0.28)
            pan_b = -0.72 if bi_k % 2 == 0 else 0.72
            add_mono_panned(dry, t0 + bo * beat, bl, 0.14, pan_b)
            add_mono_panned(dly_send, t0 + bo * beat, bl, 0.28, pan_b)

        # 4. Bouncy Orchestral Pizzicato Strings + Warm Bass enter at Bar 4!
        if b_i >= 4:
            for p_off, p_idx in ((0.0, 0), (0.5, 2), (1.0, 1), (1.5, 3), (2.0, 2), (2.5, 4), (3.0, 1), (3.5, 3)):
                pz = synth_pizzicato_strings(arp_ns[p_idx % len(arp_ns)] - 12, dur_s=0.36, vel=0.72 * dyn)
                add_mono_panned(dry, t0 + p_off * beat, pz, 0.19, -0.35 if int(p_off * 2) % 2 == 0 else 0.35)
                add_mono_panned(rev_send, t0 + p_off * beat, pz, 0.16, 0.0)
            for bo, bd, bm, bv in ((0.0, 1.8, bass_m, 0.86), (2.0, 1.0, bass_m + 7, 0.68), (3.0, 0.85, bass_m, 0.76)):
                bs = synth_hornet_bass(bm, bd * beat, vel=bv * dyn, cutoff_peak=820.0, res_q=1.6, grit=1.08)
                add_mono_panned(dry, t0 + bo * beat, bs, 0.28, 0.0)

        # 5. Symphonic Brass/String Swells & Timpani in Grand Climax (Bars 12..15)
        if b_i >= 12:
            st_b = synth_spiccato_brass_strings(pad_v[:4], dur_s=bar * 0.88, vel=0.82)
            add_stereo(dry, t0, st_b, 0.22)
            add_stereo(rev_send, t0, st_b, 0.30)
            add_mono_panned(dry, t0, synth_timpani(bass_m, 0.72), 0.34, -0.18)
            add_mono_panned(rev_send, t0, synth_timpani(bass_m, 0.55), 0.24, 0.18)
            if b_i == 12:
                mix_drum(dry, t0, "crash_swell", 0.24, 0.22, seed=911)
        if b_i >= 4:
            mix_drum(dry, t0, "kick", 0.30 * dyn, 0.0)
            mix_drum(dry, t0 + 2.0 * beat, "rim", 0.26 * dyn, -0.18)
            mix_drum(rev_send, t0 + 2.0 * beat, "rim", 0.20 * dyn, 0.22)
            for s8 in range(8):
                mix_drum(dry, t0 + s8 * (beat * 0.5), "shaker", (0.14 if s8 % 2 == 0 else 0.08) * dyn, 0.32 if s8 % 2 == 0 else -0.32)

    # 6. Signature Aetherfall Adventure Leitmotif (Woodwind/Flute enters gracefully at Bar 4!)
    melody_raw = [
        # Bars 4-7: Theme Statement (D -> F# -> A -> G -> F# -> E -> D!)
        (4, 0.0, 1.0, 74, 0.88), (4, 1.0, 0.5, 78, 0.86), (4, 1.5, 1.5, 81, 0.94), (4, 3.0, 1.0, 79, 0.88),
        (5, 0.0, 1.5, 76, 0.88), (5, 1.5, 0.5, 77, 0.84), (5, 2.0, 1.75, 81, 0.92),
        (6, 0.0, 1.0, 79, 0.90), (6, 1.0, 0.5, 78, 0.84), (6, 1.5, 1.0, 74, 0.86), (6, 2.5, 1.25, 71, 0.82),
        (7, 0.0, 2.5, 76, 0.90), (7, 2.75, 1.0, 73, 0.80),
        # Bars 8-11: Soaring Answer
        (8, 0.0, 1.0, 74, 0.90), (8, 1.0, 0.5, 78, 0.88), (8, 1.5, 1.5, 81, 0.96), (8, 3.0, 1.0, 83, 0.94),
        (9, 0.0, 1.5, 81, 0.92), (9, 1.5, 0.5, 78, 0.86), (9, 2.0, 1.75, 76, 0.88),
        (10, 0.0, 1.0, 74, 0.90), (10, 1.0, 0.5, 78, 0.88), (10, 1.5, 1.0, 79, 0.92), (10, 2.5, 1.25, 83, 0.96),
        (11, 0.0, 2.75, 81, 0.96),
        # Bars 12-15: Grand Modal-Mixture Horizon Lift (Bb -> C -> Gm6 -> A7)
        (12, 0.0, 1.5, 81, 0.98), (12, 1.5, 0.5, 82, 0.94), (12, 2.0, 2.0, 86, 1.00),
        (13, 0.0, 1.5, 84, 0.98), (13, 1.5, 0.5, 83, 0.92), (13, 2.0, 1.75, 79, 0.94),
        (14, 0.0, 1.5, 79, 0.92), (14, 1.5, 0.5, 77, 0.88), (14, 2.0, 1.75, 74, 0.90),
        (15, 0.0, 2.5, 76, 0.92), (15, 2.75, 1.0, 74, 0.84),
    ]
    lead_ev = [(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw]
    lead = render_expressive_lead(lead_ev, total_len, style="woodwind", pan=0.06)
    dry += lead * 0.44
    dly_send += lead * 0.24
    rev_send += lead * 0.38

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=2.35, reverb_wet=0.40, delay_wet=0.30, target_rms=0.145, seed=1010,
    )
    return master, {"id": "bgm_title", "title": "Khởi Đầu Hành Trình (Menu)", "bpm": bpm, "key": "D Maj + Bb/C Mixture"}


def compose_town_day() -> tuple[np.ndarray, dict]:
    """
    Track 2: "Thánh Địa Bình Yên" (Sanctuary Town Day — Terraria 1.4 'Town Day' Spirit!)
    108 BPM | 16 Bars (35.56s) | G Major / Mixolydian + Warm Borrowed Cm6 (iv)
    Cozy acoustic fingerpicking guitar, bouncy orchestral pizzicato, wooden marimba & sunny woodwind!
    """
    bpm = 108.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 16
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(3.8 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    chords = [
        (43, [55, 59, 62, 66, 69], [67, 71, 74, 78, 81, 78, 74, 71]),  # 0: Gmaj9
        (42, [54, 59, 62, 67, 69], [67, 71, 74, 79, 74, 71, 67, 71]),  # 1: G/F#
        (40, [52, 55, 59, 62, 66], [64, 67, 71, 74, 78, 74, 71, 67]),  # 2: Em9
        (38, [50, 57, 62, 66, 69], [66, 69, 74, 78, 81, 78, 74, 69]),  # 3: Dadd9
        (48, [55, 60, 64, 67, 71], [67, 72, 76, 79, 83, 79, 76, 72]),  # 4: Cmaj9
        (45, [52, 57, 60, 64, 67], [64, 69, 72, 76, 79, 76, 72, 69]),  # 5: Am7
        (48, [55, 60, 63, 67, 69], [67, 72, 75, 79, 81, 79, 75, 72]),  # 6: Cm6 (signature nostalgic Town iv!)
        (38, [50, 55, 60, 62, 66], [67, 72, 74, 78, 81, 78, 74, 69]),  # 7: D9sus4 -> D
        # Section B (Bars 8..15: Bustling Cozy Village Craft!)
        (48, [55, 60, 64, 67, 71], [72, 76, 79, 83, 86, 83, 79, 76]),  # 8: Cmaj9
        (38, [50, 57, 62, 66, 69], [69, 74, 78, 81, 83, 81, 78, 74]),  # 9: D6
        (47, [54, 59, 62, 66, 69], [66, 71, 74, 78, 81, 78, 74, 71]),  # 10: Bm7
        (40, [52, 55, 59, 62, 67], [67, 71, 74, 79, 83, 79, 74, 71]),  # 11: Em7
        (45, [52, 57, 60, 64, 69], [69, 72, 76, 79, 81, 79, 76, 72]),  # 12: Am9
        (48, [55, 60, 64, 67, 71], [67, 72, 76, 79, 83, 79, 76, 72]),  # 13: Cmaj7
        (41, [53, 57, 60, 64, 67], [65, 69, 72, 76, 79, 76, 72, 69]),  # 14: Fmaj9 (Mixolydian bVII warmth!)
        (38, [50, 55, 60, 62, 66], [67, 72, 74, 78, 79, 78, 74, 71]),  # 15: D9sus4 turnaround
    ]

    for b_i, (bass_m, pad_v, arp_ns) in enumerate(chords):
        t0 = b_i * bar
        # Section dynamics: intimate cozy guitar Bars 0-3, bustling pizzicato & percussion Bars 4-15!
        dyn = 0.68 if b_i < 4 else (0.92 if b_i < 8 else 1.06)

        if b_i >= 4:
            pad = synth_analog_pad(pad_v[:4], bar, cutoff_start=720.0, cutoff_end=1350.0, res_q=1.2, width=0.76)
            add_stereo(dry, t0, pad, 0.16 * dyn)
            add_stereo(rev_send, t0, pad, 0.18 * dyn)

        # 1. Warm Fingerpicked Acoustic Nylon Guitar (main cozy rhythmic engine!)
        for step in range(8):
            st_t = t0 + step * (beat * 0.5)
            m_g = arp_ns[step % len(arp_ns)] - (12 if step in (0, 4) else 0)
            vel_g = (0.86 if step in (0, 3, 6) else 0.58) * dyn
            g_sig = synth_nylon_harp(m_g, dur_s=0.95, vel=vel_g)
            add_mono_panned(dry, st_t, g_sig, 0.25, -0.45 if step % 2 == 0 else 0.35)
            add_mono_panned(rev_send, st_t, g_sig, 0.16, 0.10)

        # 2. Playful Bouncy Orchestral Pizzicato Strings (enters Bar 2!)
        if b_i >= 2:
            for p_step in (0.0, 0.75, 1.5, 2.0, 2.75, 3.5):
                pm = arp_ns[int(p_step * 2) % len(arp_ns)] - 12
                pz = synth_pizzicato_strings(pm, dur_s=0.32, vel=0.76 * dyn)
                add_mono_panned(dry, t0 + p_step * beat, pz, 0.22, 0.42 if int(p_step * 4) % 2 == 0 else -0.42)

        # 3. Gentle Wooden Crystal Marimba Sparkle (Section B)
        if b_i >= 8:
            for m_off in (0.5, 1.5, 2.5, 3.5):
                mb = synth_crystal_bell(arp_ns[int(m_off * 2) % len(arp_ns)], dur_s=0.45, vel=0.58)
                add_mono_panned(dry, t0 + m_off * beat, mb, 0.15, -0.58 if int(m_off) % 2 == 0 else 0.58)
                add_mono_panned(dly_send, t0 + m_off * beat, mb, 0.20, 0.55)

        # 4. Warm Round Acoustic-Analog Bass
        for bo, bd, bm, bv in ((0.0, 1.4, bass_m, 0.85), (1.5, 0.8, bass_m + 7, 0.68), (2.5, 1.2, bass_m, 0.80)):
            bs = synth_hornet_bass(bm, bd * beat, vel=bv * dyn, cutoff_peak=580.0, res_q=1.25, grit=1.02)
            add_mono_panned(dry, t0 + bo * beat, bs, 0.28, 0.0)

        # 5. Cozy Brushed Shaker & Soft Wooden Rimshot
        if b_i >= 4:
            for s8 in range(8):
                mix_drum(dry, t0 + s8 * (beat * 0.5), "shaker", (0.20 if s8 % 2 == 0 else 0.11) * dyn, 0.36 if s8 % 2 == 0 else -0.36)
            mix_drum(dry, t0, "kick", 0.30 * dyn, 0.0)
            mix_drum(dry, t0 + 2.5 * beat, "kick", 0.22 * dyn, 0.0)
            mix_drum(dry, t0 + 1.0 * beat, "rim", 0.28 * dyn, -0.22)
            mix_drum(dry, t0 + 3.0 * beat, "rim", 0.32 * dyn, 0.22)

    # 6. Cheerful Pastoral Woodwind Melody (Call-and-Response!)
    melody_raw = [
        (0, 0.5, 0.5, 74, 0.78), (0, 1.0, 1.0, 79, 0.88), (0, 2.0, 0.5, 81, 0.84), (0, 2.5, 1.25, 83, 0.90),
        (1, 0.0, 1.5, 81, 0.86), (1, 1.5, 0.5, 79, 0.80), (1, 2.0, 1.5, 74, 0.84),
        (2, 0.5, 0.5, 71, 0.78), (2, 1.0, 1.0, 74, 0.86), (2, 2.0, 0.5, 76, 0.84), (2, 2.5, 1.5, 79, 0.90),
        (3, 0.0, 2.25, 78, 0.86), (3, 2.5, 1.0, 74, 0.80),
        (4, 0.0, 1.0, 76, 0.88), (4, 1.0, 0.5, 79, 0.86), (4, 1.5, 1.0, 83, 0.92), (4, 2.5, 1.25, 81, 0.88),
        (5, 0.0, 1.5, 79, 0.88), (5, 1.5, 0.5, 76, 0.82), (5, 2.0, 1.5, 72, 0.84),
        (6, 0.0, 1.5, 75, 0.90), (6, 1.5, 0.5, 79, 0.88), (6, 2.0, 1.75, 81, 0.92),
        (7, 0.0, 2.5, 78, 0.88), (7, 2.75, 0.75, 74, 0.80),
        # Section B
        (8, 0.0, 1.5, 83, 0.94), (8, 1.5, 0.5, 86, 0.92), (8, 2.0, 1.0, 88, 0.96), (8, 3.0, 1.0, 83, 0.90),
        (9, 0.0, 1.5, 81, 0.92), (9, 1.5, 0.5, 78, 0.86), (9, 2.0, 1.75, 74, 0.88),
        (10, 0.0, 1.0, 78, 0.90), (10, 1.0, 0.5, 81, 0.88), (10, 1.5, 1.0, 83, 0.94), (10, 2.5, 1.25, 79, 0.88),
        (11, 0.0, 2.25, 76, 0.88), (11, 2.5, 1.0, 79, 0.86),
        (12, 0.0, 1.0, 81, 0.92), (12, 1.0, 0.5, 83, 0.90), (12, 1.5, 1.0, 84, 0.94), (12, 2.5, 1.25, 81, 0.88),
        (13, 0.0, 1.5, 79, 0.90), (13, 1.5, 0.5, 76, 0.84), (13, 2.0, 1.5, 79, 0.90),
        (14, 0.0, 1.5, 77, 0.92), (14, 1.5, 0.5, 81, 0.90), (14, 2.0, 1.75, 79, 0.90),
        (15, 0.0, 2.5, 78, 0.88), (15, 2.75, 0.75, 74, 0.80),
    ]
    lead = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw], total_len, style="woodwind", pan=-0.08)
    dry += lead * 0.42
    dly_send += lead * 0.20
    rev_send += lead * 0.34

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=1.75, reverb_wet=0.32, delay_wet=0.24, target_rms=0.145, seed=1020,
    )
    return master, {"id": "bgm_town_day", "title": "Thánh Địa Bình Yên (Làng NPC)", "bpm": bpm, "key": "G Maj / Cm6 Warmth"}


def compose_overworld_day() -> tuple[np.ndarray, dict]:
    """
    Track 3: "Gió Sớm Thảo Nguyên Aether" (Overworld Exploration — Authentic Terraria 'Overworld Day' Craft!)
    136 BPM | 24 Bars (42.35s) | D Major + Chromatic Mediants (Fmaj7, Bbmaj7, C)
    Dynamic Multi-Section Arc:
      Bars 0-3  : Iconic syncopated Resonant Hornet Bass + Bouncy Pizzicato + Stereo Terraria Modular Bleeps!
      Bars 4-11 : Section A — Crisp PolyBLEP PWM Synth Lead states Aetherfall surface theme in Call-and-Response with Strings/Harp!
      Bars 12-15: Breathing Filter-Swept Breakdown (drums drop to shaker/rim, resonant LPF sweeps 500Hz -> 3600Hz + sparkling bleeps!)
      Bars 16-23: Section B — Full 136 BPM Driving Climax with Brass/String Counter-Melody + Cascading 16th Bleep Arps!
    """
    bpm = 136.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 24
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(3.8 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    chords = [
        # Intro Groove (Bars 0..3): D -> G -> Fmaj7 -> A7sus4
        (38, [50, 57, 62, 66], [62, 66, 69, 74, 78, 74, 69, 66]),  # 0: D
        (43, [50, 55, 59, 62], [67, 71, 74, 79, 81, 79, 74, 71]),  # 1: G
        (41, [53, 57, 60, 64], [65, 69, 72, 76, 81, 76, 72, 69]),  # 2: Fmaj7 (chromatic mediant!)
        (45, [52, 57, 62, 64], [64, 69, 74, 76, 79, 76, 73, 69]),  # 3: Asus4 -> A
        # Section A (Bars 4..11): Adventurous Surface Melody
        (38, [50, 57, 62, 66], [62, 66, 69, 74, 78, 74, 69, 66]),  # 4: D
        (45, [52, 57, 61, 64], [64, 69, 73, 76, 81, 76, 73, 69]),  # 5: A
        (47, [50, 54, 59, 62], [62, 66, 71, 74, 78, 74, 71, 66]),  # 6: Bm
        (43, [50, 55, 59, 62], [67, 71, 74, 79, 83, 79, 74, 71]),  # 7: G
        (41, [53, 57, 60, 64], [65, 69, 72, 76, 81, 76, 72, 69]),  # 8: Fmaj7
        (48, [55, 60, 64, 67], [67, 72, 76, 79, 84, 79, 76, 72]),  # 9: C
        (46, [53, 58, 62, 65], [65, 70, 74, 77, 81, 77, 74, 70]),  # 10: Bbmaj7 (borrowed bVI!)
        (45, [52, 57, 61, 67], [64, 69, 73, 76, 81, 76, 73, 69]),  # 11: A7
        # Breakdown Filter-Sweep Bridge (Bars 12..15): Breathing space!
        (43, [50, 55, 59, 66], [67, 71, 74, 78, 83, 78, 74, 71]),  # 12: Gmaj7
        (42, [49, 54, 57, 64], [66, 69, 73, 76, 81, 76, 73, 69]),  # 13: F#m7
        (40, [52, 55, 59, 62], [64, 67, 71, 74, 79, 74, 71, 67]),  # 14: Em7
        (45, [52, 57, 62, 64], [69, 74, 76, 79, 81, 79, 76, 73]),  # 15: A7sus4 riser!
        # Section B (Bars 16..23): Soaring Heroic Horizon Climax!
        (38, [50, 57, 62, 66], [69, 74, 78, 81, 86, 81, 78, 74]),  # 16: D
        (43, [50, 55, 59, 62], [67, 71, 74, 79, 83, 79, 74, 71]),  # 17: G
        (47, [50, 54, 59, 62], [66, 71, 74, 78, 83, 78, 74, 71]),  # 18: Bm7
        (41, [53, 57, 60, 64], [65, 69, 72, 76, 81, 76, 72, 69]),  # 19: Fmaj7
        (46, [53, 58, 62, 65], [65, 70, 74, 77, 82, 77, 74, 70]),  # 20: Bbmaj7
        (48, [55, 60, 64, 67], [67, 72, 76, 79, 84, 79, 76, 72]),  # 21: C
        (43, [50, 55, 59, 64], [67, 71, 74, 76, 83, 76, 74, 71]),  # 22: G6
        (45, [52, 57, 61, 67], [69, 73, 76, 79, 85, 81, 76, 73]),  # 23: A7 -> explosive loop to Bar 0!
    ]

    for b_i, (bass_m, pad_v, arp_ns) in enumerate(chords):
        t0 = b_i * bar
        is_intro = b_i < 4
        is_break = 12 <= b_i <= 15
        is_climax = b_i >= 16

        # 1. Sweeping Albino-Style Analog Pad (dramatic LPF riser across Breakdown Bars 12..15!)
        if is_break:
            u_br = (b_i - 12) / 4.0
            pad = synth_analog_pad(pad_v, bar, cutoff_start=520.0 + u_br * 2200.0, cutoff_end=1100.0 + u_br * 2800.0, res_q=2.35, width=0.86)
            add_stereo(dry, t0, pad, 0.28)
            add_stereo(rev_send, t0, pad, 0.30)
        elif not is_intro:
            pad = synth_analog_pad(pad_v, bar, cutoff_start=1100.0, cutoff_end=1850.0, res_q=1.35, width=0.80)
            add_stereo(dry, t0, pad, 0.18 if not is_climax else 0.24)
            add_stereo(rev_send, t0, pad, 0.20)

        # 2. Iconic Syncopated Terraria Modular "Bleeps & Bloops" (Stereo Ping-Pong Ear-Candy!)
        bleep_grid = (0.5, 1.25, 2.5, 3.25) if not is_climax else (0.25, 0.75, 1.5, 2.25, 2.75, 3.5)
        for bk, bo in enumerate(bleep_grid):
            bm = arp_ns[(bk + b_i) % len(arp_ns)] + (12 if bk % 2 == 1 else 0)
            chirp = 0.5 if (bk == 0 and b_i % 2 == 0) else (-0.4 if bk == 2 else 0.0)
            bl = synth_terraria_bleep(bm, dur_s=0.13, vel=0.72 if is_climax else 0.62, chirp_semi=chirp, duty=0.22)
            pan_b = -0.74 if bk % 2 == 0 else 0.74
            add_mono_panned(dry, t0 + bo * beat, bl, 0.18 if is_break else 0.15, pan_b)
            add_mono_panned(dly_send, t0 + bo * beat, bl, 0.28, pan_b)

        # 3. Bouncy Orchestral Pizzicato Strings + Acoustic Harp (building & exploration craft vibe!)
        for step in range(8):
            st_t = t0 + step * (beat * 0.5)
            pan_p = -0.52 + (step / 7.0) * 1.04
            if not is_break:
                pz = synth_pizzicato_strings(arp_ns[step % len(arp_ns)] - 12, dur_s=0.30, vel=0.80 if step in (0, 3, 6) else 0.56)
                add_mono_panned(dry, st_t, pz, 0.21, pan_p * 0.8)
            else:
                cb = synth_crystal_bell(arp_ns[step % len(arp_ns)] + 12, dur_s=0.55, vel=0.66 if step % 2 == 0 else 0.44)
                add_mono_panned(dry, st_t, cb, 0.16, pan_p)
                add_mono_panned(dly_send, st_t, cb, 0.26, pan_p)

        # 4. Hypnotic Syncopated Resonant Hornet Synth-Bass (drops out during Breakdown Bars 12-13 for breath!)
        if not (12 <= b_i <= 13):
            bass_pat = [
                (0.0, 0.55, bass_m, 1.00),
                (0.75, 0.40, bass_m + 12, 0.78),
                (1.5, 0.65, bass_m + 7, 0.88),
                (2.25, 0.40, bass_m, 0.84),
                (2.75, 0.45, bass_m + 12, 0.80),
                (3.5, 0.42, bass_m + (7 if b_i % 2 == 0 else 10), 0.76),
            ]
            for bo, bd, bm, bv in bass_pat:
                bs = synth_hornet_bass(bm, bd * beat, vel=bv * (0.72 if b_i in (14, 15) else 1.0), cutoff_peak=1680.0 if is_climax else 1350.0, res_q=2.4, grit=1.22)
                add_mono_panned(dry, t0 + bo * beat, bs, 0.34, 0.0)

        # 5. Orchestral Brass/String Counter-Stabs in Climax (Bars 16..23)
        if is_climax:
            for sb in (0.0, 1.5, 3.0):
                st_sig = synth_spiccato_brass_strings(pad_v, dur_s=0.38 * beat, vel=0.76 if sb == 0.0 else 0.58)
                add_stereo(dry, t0 + sb * beat, st_sig, 0.20)
                add_stereo(rev_send, t0 + sb * beat, st_sig, 0.22)

        # 6. Driving 136 BPM Hybrid Drum Groove (drops out in Breakdown Bars 12-14 -> snare build Bar 15 -> crash Bar 16!)
        if b_i in (4, 16):
            mix_drum(dry, t0, "crash_swell", 0.28, 0.28, seed=401 + b_i)
            mix_drum(rev_send, t0, "crash_swell", 0.26, -0.28, seed=401 + b_i)
        if is_break:
            for s8 in range(8):
                mix_drum(dry, t0 + s8 * (beat * 0.5), "shaker", 0.16, 0.32 if s8 % 2 == 0 else -0.32)
            if b_i == 15:
                for ti, t_off in enumerate((1.5, 2.0, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    mix_drum(dry, t0 + t_off * beat, "snare" if ti >= 4 else "tom", 0.28 + ti * 0.04, -0.35 + ti * 0.10)
        else:
            for s16 in range(16):
                st = t0 + s16 * (beat * 0.25)
                if s16 in (0, 6, 10) or (is_climax and s16 == 14 and b_i % 2 == 1):
                    mix_drum(dry, st, "kick", 0.52 if s16 == 0 else 0.38, 0.0)
                if s16 in (4, 12):
                    dk = "rim" if is_intro else "snare"
                    mix_drum(dry, st, dk, 0.44 if dk == "snare" else 0.40, -0.08)
                    mix_drum(rev_send, st, dk, 0.18, 0.12)
                if s16 % 2 == 0:
                    mix_drum(dry, st, "hat_o" if (s16 == 14 and b_i % 4 == 3) else "hat_c", 0.20 if s16 % 4 == 0 else 0.12, 0.26 if s16 % 4 == 0 else -0.26)

    # 7. Call-and-Response Counterpoint Melodies!
    # Voice A: Crisp Terraria PolyBLEP PWM Synth Lead (leaping playful adventure phrases!)
    pwm_mel = [
        # Section A (Bars 4..11) — Aetherfall Leitmotif in 136 BPM syncopated bounce!
        (4, 0.0, 0.75, 74, 0.90), (4, 0.75, 0.75, 78, 0.92), (4, 1.5, 1.0, 81, 0.96), (4, 2.5, 1.25, 79, 0.90),
        (5, 0.0, 1.0, 76, 0.88), (5, 1.0, 0.5, 73, 0.84), (5, 1.5, 1.5, 76, 0.90),
        (8, 0.0, 0.75, 77, 0.92), (8, 0.75, 0.75, 81, 0.94), (8, 1.5, 1.0, 84, 0.98), (8, 2.5, 1.25, 81, 0.90),
        (9, 0.0, 1.25, 79, 0.92), (9, 1.5, 0.5, 76, 0.86), (9, 2.0, 1.5, 79, 0.90),
        (10, 0.0, 1.0, 82, 0.95), (10, 1.0, 0.5, 81, 0.90), (10, 1.5, 1.0, 77, 0.90), (10, 2.5, 1.25, 74, 0.86),
        (11, 0.0, 2.5, 76, 0.92),
        # Section B (Bars 16..23) — Soaring Chromatic-Mediant Climax!
        (16, 0.0, 0.75, 81, 0.96), (16, 0.75, 0.75, 83, 0.94), (16, 1.5, 1.0, 86, 1.00), (16, 2.5, 1.25, 81, 0.94),
        (17, 0.0, 1.25, 79, 0.94), (17, 1.5, 0.5, 78, 0.88), (17, 2.0, 1.75, 83, 0.96),
        (18, 0.0, 1.0, 81, 0.94), (18, 1.0, 0.5, 78, 0.88), (18, 1.5, 1.0, 74, 0.90), (18, 2.5, 1.25, 78, 0.90),
        (19, 0.0, 1.5, 81, 0.96), (19, 1.5, 0.5, 84, 0.94), (19, 2.0, 1.75, 81, 0.94),
        (20, 0.0, 1.0, 82, 0.98), (20, 1.0, 0.5, 81, 0.92), (20, 1.5, 1.0, 86, 1.00), (20, 2.5, 1.25, 82, 0.94),
        (21, 0.0, 1.5, 84, 0.98), (21, 1.5, 0.5, 81, 0.92), (21, 2.0, 1.75, 79, 0.94),
        (22, 0.0, 1.5, 83, 0.96), (22, 1.5, 0.5, 81, 0.92), (22, 2.0, 1.5, 79, 0.92),
        (23, 0.0, 2.5, 81, 0.98), (23, 2.75, 0.75, 76, 0.88),
    ]
    # Voice B: Warm Woodwind Answering Counter-Melody in Bars 6-7 & Breakdown Bars 12-15!
    ans_mel = [
        (6, 0.0, 1.0, 78, 0.86), (6, 1.0, 0.5, 79, 0.84), (6, 1.5, 1.0, 81, 0.90), (6, 2.5, 1.25, 78, 0.86),
        (7, 0.0, 1.5, 79, 0.90), (7, 1.5, 0.5, 74, 0.84), (7, 2.0, 1.5, 71, 0.84),
        (12, 0.0, 1.5, 79, 0.84), (12, 1.5, 1.0, 78, 0.82), (12, 2.5, 1.5, 74, 0.80),
        (13, 0.0, 2.0, 76, 0.84), (13, 2.5, 1.25, 73, 0.80),
        (14, 0.0, 1.5, 74, 0.86), (14, 1.5, 1.0, 76, 0.88), (14, 2.5, 1.5, 79, 0.90),
        (15, 0.0, 2.5, 81, 0.94),
    ]
    lead_a = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in pwm_mel], total_len, style="pwm_lead", pan=0.14)
    lead_b = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in ans_mel], total_len, style="woodwind", pan=-0.18)
    dry += lead_a * 0.44 + lead_b * 0.42
    dly_send += lead_a * 0.24 + lead_b * 0.22
    rev_send += lead_a * 0.28 + lead_b * 0.34

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=1.80, reverb_wet=0.32, delay_wet=0.28, target_rms=0.158, seed=1030,
    )
    return master, {"id": "bgm_overworld", "title": "Gió Sớm Thảo Nguyên (Ngày)", "bpm": bpm, "key": "D Maj + F/Bb Mediants"}


def compose_night_sanctuary() -> tuple[np.ndarray, dict]:
    """
    Track 4: "Đêm Tinh Vân Cổ Điện" (Overworld Night / Space — Terraria 'Night' & 'Space' Spirit!)
    88 BPM | 16 Bars (43.64s) | E Aeolian / Dorian with Haunting Phrygian bII (Fmaj7) Shimmer
    Breathing resonant LPF analog pad + Formant Choir + Lonely Starlight Modular Bleeps + Rhodes + Ocarina!
    """
    bpm = 88.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 16
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(4.4 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    chords = [
        (40, [52, 55, 59, 62, 66], [71, 74, 78, 83, 86, 78], "ohh"),  # 0: Em9
        (40, [52, 57, 59, 64, 66], [71, 76, 78, 83, 78, 76], "ohh"),  # 1: Em(add11) pedal
        (48, [55, 60, 64, 66, 71], [72, 76, 78, 83, 86, 78], "ahh"),  # 2: Cmaj7(#11) (cosmic Lydian lift!)
        (47, [54, 59, 62, 66, 69], [71, 74, 78, 81, 83, 78], "ohh"),  # 3: Bm7
        # Section A (Bars 4..11): Mysterious Nocturne Groove
        (45, [52, 57, 60, 64, 67], [69, 72, 76, 79, 84, 79], "ohh"),  # 4: Am9
        (41, [53, 57, 60, 64, 69], [69, 72, 76, 81, 76, 72], "ehh"),  # 5: Fmaj7 (eerie Phrygian bII!)
        (40, [52, 55, 59, 62, 66], [71, 74, 78, 83, 78, 74], "ohh"),  # 6: Em9
        (47, [54, 57, 60, 63, 66], [71, 75, 78, 81, 83, 75], "ahh"),  # 7: B7(b9) tension
        (48, [55, 60, 64, 67, 71], [72, 76, 79, 83, 88, 83], "ahh"),  # 8: Cmaj9
        (38, [50, 57, 60, 64, 66], [69, 72, 76, 78, 81, 76], "ohh"),  # 9: D9
        (43, [50, 55, 59, 62, 66], [71, 74, 78, 83, 86, 78], "ahh"),  # 10: Gmaj9
        (47, [54, 59, 62, 66, 69], [71, 74, 78, 81, 83, 78], "ohh"),  # 11: Bm7
        # Section B (Bars 12..15): Deep Starlight Choir & Floating Silence
        (45, [52, 57, 60, 64, 67], [72, 76, 79, 84, 88, 79], "ahh"),  # 12: Am9
        (41, [53, 57, 60, 64, 67], [72, 76, 79, 81, 84, 79], "ohh"),  # 13: Fmaj9 (Phrygian shimmer)
        (40, [52, 55, 59, 62, 66], [71, 74, 78, 83, 86, 78], "ohh"),  # 14: Em9
        (47, [54, 57, 62, 64, 66], [71, 74, 76, 78, 81, 76], "ohh"),  # 15: B9sus4 -> resolve to Em9
    ]

    for b_i, (bass_m, pad_v, stars, vow) in enumerate(chords):
        t0 = b_i * bar
        is_sparse = b_i < 4 or b_i >= 14
        dyn = 0.64 if is_sparse else (0.94 if b_i < 12 else 1.06)

        # 1. Breathing Resonant-LPF Analog Pad + Formant Choir Swell
        c_lo = 420.0 if is_sparse else 650.0
        c_hi = 1150.0 if is_sparse else 1850.0
        pad = synth_analog_pad(pad_v[:4], bar, cutoff_start=c_lo, cutoff_end=c_hi, res_q=1.85, width=0.88, attack_s=0.60, release_s=0.95)
        add_stereo(dry, t0, pad, 0.22 * dyn)
        add_stereo(rev_send, t0, pad, 0.30 * dyn)
        if b_i in (0, 2, 8, 12, 13):
            ch = synth_formant_choir(pad_v[1:], bar, vowel=vow, width=0.88, attack_s=0.65, release_s=1.05)
            add_stereo(dry, t0, ch, 0.18)
            add_stereo(rev_send, t0, ch, 0.32)

        # 2. Warm Stereo Rhodes Electric Piano
        rh1 = synth_rhodes_chord(pad_v[1:], beat * 2.5, vel=0.72 * dyn)
        add_stereo(dry, t0, rh1, 0.22)
        add_stereo(rev_send, t0, rh1, 0.22)
        if not is_sparse:
            rh2 = synth_rhodes_chord([m + 12 if k == 0 else m for k, m in enumerate(pad_v[1:])], beat * 1.4, vel=0.52)
            add_stereo(dry, t0 + 2.5 * beat, rh2, 0.18)
            add_stereo(dly_send, t0 + 2.5 * beat, rh2, 0.18)

        # 3. Lonely Nocturnal Terraria Starlight Bleeps + Celesta Constellations
        for ks, st_off in enumerate((0.0, 1.0, 1.75, 2.75, 3.5)):
            nm = stars[ks % len(stars)]
            pan_s = -0.78 + (ks / 4.0) * 1.56 * (1.0 if b_i % 2 == 0 else -1.0)
            if ks in (1, 4):
                bl = synth_terraria_bleep(nm, dur_s=0.22, vel=0.46 * dyn, chirp_semi=-0.25 if ks == 4 else 0.25, duty=0.32)
                add_mono_panned(dry, t0 + st_off * beat, bl, 0.13, pan_s)
                add_mono_panned(dly_send, t0 + st_off * beat, bl, 0.28, pan_s)
            else:
                cb = synth_crystal_bell(nm, dur_s=1.05, vel=0.54 * dyn)
                add_mono_panned(dry, t0 + st_off * beat, cb, 0.15, pan_s)
                add_mono_panned(dly_send, t0 + st_off * beat, cb, 0.24, pan_s)
                add_mono_panned(rev_send, t0 + st_off * beat, cb, 0.22, -pan_s)

        # 4. Deep Sub-Resonant Nocturnal Bass & Soft Pulse Percussion (enters Bar 4, recedes Bar 14!)
        if not is_sparse:
            for bo, bd, bm, bv in ((0.0, 1.7, bass_m, 0.86), (2.25, 1.4, bass_m + 7, 0.66)):
                bs = synth_hornet_bass(bm, bd * beat, vel=bv, cutoff_peak=640.0, res_q=1.8, grit=1.10)
                add_mono_panned(dry, t0 + bo * beat, bs, 0.28, 0.0)
            mix_drum(dry, t0, "kick", 0.34, 0.0)
            mix_drum(dry, t0 + 2.5 * beat, "kick", 0.26, 0.0)
            mix_drum(dry, t0 + 2.0 * beat, "rim", 0.32, -0.22)
            mix_drum(dly_send, t0 + 2.0 * beat, "rim", 0.20, 0.34)
            for s8 in range(8):
                mix_drum(dry, t0 + s8 * (beat * 0.5), "shaker", 0.14 if s8 % 2 == 0 else 0.07, 0.34 if s8 % 2 == 0 else -0.34)

    # 5. Haunting Floating Starlight Glass-Ocarina Melody (enters Bar 2!)
    melody_raw = [
        (2, 0.5, 1.5, 78, 0.80), (2, 2.0, 2.0, 76, 0.84),
        (3, 0.0, 2.0, 74, 0.80), (3, 2.5, 1.25, 71, 0.74),
        (4, 0.0, 1.5, 72, 0.84), (4, 1.5, 1.0, 76, 0.88), (4, 2.5, 1.5, 79, 0.90),
        (5, 0.0, 2.25, 81, 0.92), (5, 2.5, 1.25, 76, 0.84),
        (6, 0.0, 1.5, 74, 0.86), (6, 1.5, 1.0, 78, 0.88), (6, 2.5, 1.5, 76, 0.84),
        (7, 0.0, 2.75, 75, 0.88),
        (8, 0.0, 1.5, 79, 0.92), (8, 1.5, 0.5, 83, 0.88), (8, 2.0, 2.0, 86, 0.94),
        (9, 0.0, 1.5, 81, 0.90), (9, 1.5, 1.0, 78, 0.86), (9, 2.5, 1.5, 76, 0.84),
        (10, 0.0, 2.0, 79, 0.90), (10, 2.0, 1.0, 83, 0.92), (10, 3.0, 1.0, 81, 0.88),
        (11, 0.0, 2.5, 78, 0.88), (11, 2.75, 1.0, 74, 0.80),
        (12, 0.0, 1.5, 76, 0.90), (12, 1.5, 1.0, 79, 0.92), (12, 2.5, 1.5, 84, 0.95),
        (13, 0.0, 2.5, 81, 0.92), (13, 2.75, 1.0, 76, 0.84),
        (14, 0.0, 2.0, 74, 0.84), (14, 2.0, 1.75, 71, 0.78),
    ]
    lead = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw], total_len, style="nocturnal", pan=-0.08)
    dry += lead * 0.42
    dly_send += lead * 0.30
    rev_send += lead * 0.44

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=2.50, reverb_wet=0.44, delay_wet=0.35, target_rms=0.132, seed=1040,
    )
    return master, {"id": "bgm_night", "title": "Đêm Tinh Vân Cổ Điện (Đêm)", "bpm": bpm, "key": "E Aeolian / Phrygian bII"}


def compose_underground_caverns() -> tuple[np.ndarray, dict]:
    """
    Track 5: "Mạch Ngầm Tinh Thể" (Underground Caverns — Authentic Terraria 'Underground / Aether' Vibe!)
    114 BPM | 16 Bars (33.68s) | G Dorian + Quartal #11 & Abmaj7 Chromatic Mystery
    Dynamic Arc:
      Bars 0-3  : Sparse cavernous crystal drips + echoing Sample-and-Hold Modular Bleeps (iconic Terraria cave telemetry!)
      Bars 4-11 : Squelchy 24dB Resonant Hornet Funk-Cave Bassline drops in + curious angular PWM-Clarinet lead!
      Bars 12-15: Bioluminescent Crystal Depths Climax (Formant Choir shimmer + wide ping-pong bleeps + funky toms!)
    """
    bpm = 114.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 16
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(4.0 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    chords = [
        (43, [50, 55, 58, 62, 65], [67, 70, 74, 77, 81, 74]),  # 0: Gm9
        (43, [52, 55, 58, 60, 64], [67, 72, 76, 79, 76, 72]),  # 1: C9/G (Dorian bounce)
        (43, [50, 55, 58, 62, 65], [67, 70, 74, 79, 74, 70]),  # 2: Gm9
        (39, [51, 55, 58, 62, 69], [67, 70, 74, 81, 74, 70]),  # 3: Ebmaj7(#11)
        (43, [50, 55, 58, 62, 65], [67, 70, 74, 77, 81, 74]),  # 4: Gm9 (Bass drops!)
        (43, [52, 55, 58, 60, 64], [67, 72, 76, 79, 82, 76]),  # 5: C9/G
        (36, [48, 55, 58, 62, 63], [67, 72, 75, 79, 82, 75]),  # 6: Cm9
        (38, [50, 54, 60, 63, 66], [69, 72, 75, 78, 81, 74]),  # 7: D7(#9) mystery tension
        (39, [51, 55, 58, 62, 65], [70, 74, 77, 82, 77, 74]),  # 8: Ebmaj9
        (44, [51, 56, 60, 63, 67], [72, 75, 79, 84, 79, 75]),  # 9: Abmaj7 (eerie Phrygian bII!)
        (38, [50, 53, 57, 60, 67], [69, 72, 74, 79, 74, 72]),  # 10: Dm11
        (43, [50, 55, 58, 62, 65], [67, 70, 74, 79, 82, 74]),  # 11: Gm9
        (36, [48, 55, 58, 62, 63], [67, 72, 75, 79, 84, 79]),  # 12: Cm9
        (41, [53, 58, 60, 63, 65], [70, 72, 75, 77, 82, 77]),  # 13: F9sus4
        (46, [53, 58, 62, 65, 69], [70, 74, 77, 81, 86, 77]),  # 14: Bbmaj7
        (38, [50, 54, 60, 63, 66], [69, 72, 75, 78, 81, 75]),  # 15: D7(#9) turnaround
    ]

    for b_i, (bass_m, pad_v, drops) in enumerate(chords):
        t0 = b_i * bar
        is_intro = b_i < 4
        dyn = 0.60 if is_intro else (0.95 if b_i < 12 else 1.08)

        # 1. Cavernous Resonant Analog Pad + Bioluminescent Choir Shimmer (Bars 12..15)
        pad = synth_analog_pad(pad_v[:4], bar, cutoff_start=480.0, cutoff_end=1280.0 if not is_intro else 820.0, res_q=2.1, width=0.86)
        add_stereo(dry, t0, pad, 0.20 * dyn)
        add_stereo(rev_send, t0, pad, 0.30 * dyn)
        if b_i >= 12:
            ch = synth_formant_choir(pad_v[1:], bar, vowel="ohh", width=0.86, attack_s=0.45)
            add_stereo(dry, t0, ch, 0.16)
            add_stereo(rev_send, t0, ch, 0.26)

        # 2. Iconic Echoing Crystal Water-Drops + Modular Sample-and-Hold Cave Bleeps!
        for di, db in enumerate((0.0, 0.75, 1.5, 2.25, 3.0, 3.5)):
            nm = drops[di % len(drops)] + (12 if di in (1, 4) else 0)
            pan_d = -0.80 if di % 2 == 0 else 0.80
            if di in (1, 4):
                bl = synth_terraria_bleep(nm, dur_s=0.14, vel=0.72 * dyn, chirp_semi=-1.2 if di == 4 else 0.8, duty=0.18)
                add_mono_panned(dry, t0 + db * beat, bl, 0.19, pan_d)
                add_mono_panned(dly_send, t0 + db * beat, bl, 0.36, pan_d)
            else:
                cb = synth_crystal_bell(nm, dur_s=0.72, vel=0.72 * dyn)
                add_mono_panned(dry, t0 + db * beat, cb, 0.18, pan_d)
                add_mono_panned(dly_send, t0 + db * beat, cb, 0.32, pan_d)
                add_mono_panned(rev_send, t0 + db * beat, cb, 0.24, -pan_d)

        # 3. Dirty Squelchy 24dB Resonant Hornet Funk-Cave Bassline (drops at Bar 4!)
        if not is_intro:
            bass_pat = [
                (0.0, 0.42, bass_m, 1.00),
                (0.75, 0.36, bass_m, 0.82),
                (1.25, 0.42, bass_m + 12, 0.80),
                (1.75, 0.58, bass_m + 10, 0.88),
                (2.5, 0.42, bass_m + 7, 0.92),
                (3.25, 0.35, bass_m + 5, 0.78),
                (3.75, 0.22, bass_m + (3 if b_i % 2 == 0 else 10), 0.76),
            ]
            for bo, bd, bm, bv in bass_pat:
                bs = synth_hornet_bass(bm, bd * beat, vel=bv, cutoff_peak=2150.0, res_q=3.2, grit=1.38)
                add_mono_panned(dry, t0 + bo * beat, bs, 0.38, 0.0)

        # 4. Quirky Echoing Cavern Percussion
        for s16 in range(16):
            st = t0 + s16 * (beat * 0.25)
            if not is_intro and (s16 in (0, 6, 10) or (b_i % 2 == 1 and s16 == 14)):
                mix_drum(dry, st, "kick", 0.50 if s16 == 0 else 0.36, 0.0)
            if s16 in (4, 12):
                mix_drum(dry, st, "rim", 0.42 * dyn, -0.20)
                mix_drum(dly_send, st, "rim", 0.26 * dyn, 0.44)
                mix_drum(rev_send, st, "rim", 0.24 * dyn, 0.22)
            if not is_intro and s16 in (2, 6, 10, 14):
                mix_drum(dry, st, "hat_o" if (s16 == 14 and b_i % 2 == 1) else "hat_c", 0.19, 0.30)
            if b_i % 4 == 3 and not is_intro and s16 in (13, 15):
                mix_drum(dry, st, "tom", 0.34, -0.38 if s16 == 13 else 0.38)

    # 5. Curious Angular Subterranean PWM-Clarinet Lead (enters Bar 4!)
    melody_raw = [
        (4, 0.0, 0.75, 74, 0.86), (4, 0.75, 0.75, 77, 0.90), (4, 1.5, 1.0, 79, 0.94), (4, 2.5, 1.25, 74, 0.84),
        (5, 0.0, 1.5, 81, 0.92), (5, 1.5, 0.5, 79, 0.86), (5, 2.0, 1.75, 76, 0.86),
        (6, 0.0, 0.75, 75, 0.88), (6, 0.75, 0.75, 79, 0.92), (6, 1.5, 1.0, 82, 0.94), (6, 2.5, 1.25, 79, 0.86),
        (7, 0.0, 2.0, 78, 0.94), (7, 2.5, 1.0, 75, 0.84),
        (8, 0.0, 1.5, 79, 0.92), (8, 1.5, 0.5, 82, 0.90), (8, 2.0, 1.5, 86, 0.96),
        (9, 0.0, 1.5, 84, 0.94), (9, 1.5, 0.5, 80, 0.88), (9, 2.0, 1.75, 79, 0.90),
        (10, 0.0, 1.5, 74, 0.88), (10, 1.5, 0.5, 77, 0.88), (10, 2.0, 1.75, 79, 0.92),
        (11, 0.0, 2.25, 82, 0.94), (11, 2.5, 1.0, 79, 0.84),
        (12, 0.0, 1.0, 75, 0.90), (12, 1.0, 0.5, 79, 0.92), (12, 1.5, 1.0, 84, 0.96), (12, 2.5, 1.25, 82, 0.90),
        (13, 0.0, 1.5, 77, 0.90), (13, 1.5, 1.0, 75, 0.86), (13, 2.5, 1.25, 72, 0.84),
        (14, 0.0, 1.5, 74, 0.92), (14, 1.5, 0.5, 77, 0.90), (14, 2.0, 1.5, 81, 0.94),
        (15, 0.0, 2.0, 78, 0.94), (15, 2.5, 1.0, 74, 0.86),
    ]
    lead = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw], total_len, style="cave_synth", pan=0.05)
    dry += lead * 0.42
    dly_send += lead * 0.30
    rev_send += lead * 0.36

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=2.35, reverb_wet=0.40, delay_wet=0.36, target_rms=0.152, seed=1050,
    )
    return master, {"id": "bgm_underground", "title": "Mạch Ngầm Tinh Thể (Hang Mỏ)", "bpm": bpm, "key": "G Dorian / Quartal #11"}


def compose_boss_dark() -> tuple[np.ndarray, dict]:
    """
    Track 6: "Cuồng Nộ Huyết Nguyệt" (Dark & Pre-Hardmode Boss — Terraria 'Boss 1 / Boss 2 / Crimson' Vibe!)
    156 BPM | 24 Bars (36.92s) | D Phrygian Dominant / Harmonic Minor
    Dynamic Arc:
      Bars 0-3  : Menacing Chromatic Riff Intro (Brass/Timpani stabs + pulsing 16th resonant bass!)
      Bars 4-11 : Section A — Relentless Boss 1/2 Adrenaline (Biting Dual PWM-Saw Lead + Double-Kick Drums!)
      Bars 12-15: Tense Half-Time Breakdown (filter-swept Phrygian choir + arpeggio tension riser -> huge snare fill!)
      Bars 16-23: Section B — Blazing Crimson Phase-2 Climax!
    """
    bpm = 156.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 24
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(3.5 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    chords = [
        # Intro Menace (Bars 0..3): Dm -> Ebmaj7 -> C#dim7 -> A7(b9)
        (38, [50, 57, 62, 65], [62, 65, 69, 74, 77, 74, 69, 65]),  # 0: Dm
        (39, [51, 55, 58, 62], [63, 67, 70, 74, 79, 74, 70, 67]),  # 1: Ebmaj7 (Phrygian bII!)
        (37, [49, 55, 58, 64], [61, 67, 70, 73, 76, 73, 70, 67]),  # 2: C#dim7
        (45, [49, 55, 58, 64], [64, 67, 70, 73, 76, 73, 70, 64]),  # 3: A7(b9)
        # Section A (Bars 4..11): Full Boss 1/2 Fury
        (38, [50, 57, 62, 65], [62, 65, 69, 74, 77, 74, 69, 65]),  # 4: Dm
        (34, [46, 53, 58, 62], [62, 65, 70, 74, 77, 74, 70, 65]),  # 5: Bbmaj7
        (43, [50, 55, 58, 64], [64, 67, 70, 74, 76, 74, 70, 67]),  # 6: Gm6
        (45, [49, 55, 58, 64], [61, 64, 67, 70, 73, 70, 67, 64]),  # 7: A7(b9)
        (38, [50, 57, 62, 65], [62, 65, 69, 74, 77, 74, 69, 65]),  # 8: Dm
        (39, [51, 55, 58, 62], [63, 67, 70, 74, 79, 74, 70, 67]),  # 9: Ebmaj7
        (43, [50, 55, 58, 62], [67, 70, 74, 79, 82, 79, 74, 70]),  # 10: Gm
        (45, [52, 57, 61, 67], [64, 69, 73, 76, 81, 76, 73, 69]),  # 11: A7
        # Half-Time Suspense Breakdown (Bars 12..15)
        (34, [46, 53, 58, 62], [65, 70, 74, 77, 81, 77, 74, 70]),  # 12: Bbmaj7
        (40, [52, 55, 58, 62], [64, 67, 70, 74, 79, 74, 70, 67]),  # 13: Em7(b5)
        (39, [51, 55, 58, 62], [63, 67, 70, 74, 79, 74, 70, 67]),  # 14: Ebmaj7
        (45, [49, 55, 58, 64], [64, 67, 70, 73, 79, 76, 73, 70]),  # 15: A7(b9) riser!
        # Section B (Bars 16..23): Relentless Crimson Climax!
        (38, [50, 57, 62, 65], [69, 74, 77, 81, 86, 81, 77, 74]),  # 16: Dm
        (34, [46, 53, 58, 65], [65, 70, 74, 77, 82, 77, 74, 70]),  # 17: Bbmaj7
        (36, [48, 55, 60, 64], [67, 72, 76, 79, 84, 79, 76, 72]),  # 18: C
        (38, [50, 57, 62, 65], [69, 74, 77, 81, 86, 81, 77, 74]),  # 19: Dm
        (39, [51, 55, 58, 62], [67, 70, 74, 79, 82, 79, 74, 70]),  # 20: Ebmaj7
        (43, [50, 55, 58, 62], [67, 70, 74, 77, 82, 77, 74, 70]),  # 21: Gm7
        (45, [52, 57, 62, 64], [69, 74, 76, 81, 86, 81, 76, 74]),  # 22: Asus4
        (45, [49, 55, 58, 64], [69, 73, 76, 79, 82, 79, 76, 73]),  # 23: A7(b9) -> loop to Bar 0!
    ]

    for b_i, (bass_m, stab_v, arp_ns) in enumerate(chords):
        t0 = b_i * bar
        is_intro = b_i < 4
        is_break = 12 <= b_i <= 15
        is_climax = b_i >= 16

        # 1. Dark Sweeping Pad + Ominous Choir in Breakdown & Climax
        if is_break:
            u_b = (b_i - 12) / 4.0
            pad = synth_analog_pad(stab_v, bar, cutoff_start=500.0 + u_b * 2000.0, cutoff_end=1100.0 + u_b * 2800.0, res_q=2.6, width=0.84)
            add_stereo(dry, t0, pad, 0.24)
            add_stereo(rev_send, t0, pad, 0.28)
            ch = synth_formant_choir(stab_v, bar, vowel="ohh", width=0.85, attack_s=0.30)
            add_stereo(dry, t0, ch, 0.20)
            add_stereo(rev_send, t0, ch, 0.26)
        else:
            # Orchestral Staccato Brass/Strings + Timpani
            stab_beats = (0.0, 2.0) if is_intro else ((0.0, 1.5, 3.0) if b_i % 2 == 0 else (0.0, 0.75, 2.0, 3.5))
            for sb in stab_beats:
                st_sig = synth_spiccato_brass_strings(stab_v, dur_s=0.34 * beat, vel=0.92 if sb == 0.0 else 0.72)
                add_stereo(dry, t0 + sb * beat, st_sig, 0.26)
                add_stereo(rev_send, t0 + sb * beat, st_sig, 0.22)
            if b_i % 2 == 0 or is_climax:
                add_mono_panned(dry, t0, synth_timpani(bass_m, 0.78), 0.34, -0.22)

        # 2. Rapid Arpeggiated Terraria Synth-Bleeps (creates frantic Boss 1/2 urgency!)
        for s8 in range(8):
            st = t0 + s8 * (beat * 0.5)
            pan_a = -0.72 + (s8 / 7.0) * 1.44 * (1.0 if b_i % 2 == 0 else -1.0)
            bl = synth_terraria_bleep(arp_ns[s8 % len(arp_ns)], dur_s=0.11, vel=0.72 if s8 % 2 == 0 else 0.52, duty=0.20)
            add_mono_panned(dry, st, bl, 0.16 if not is_break else 0.20, pan_a)
            add_mono_panned(dly_send, st, bl, 0.18, pan_a)

        # 3. Ferocious Galloping Resonant Saw-Bass Ostinato (pauses Bars 12-13 for dynamic contrast!)
        if not (12 <= b_i <= 13):
            for s8 in range(8):
                bm = bass_m + (12 if s8 in (1, 3, 5, 7) else 0)
                bv = (1.00 if s8 in (0, 4) else 0.80) * (0.76 if is_intro else 1.0)
                bs = synth_hornet_bass(bm, beat * 0.44, vel=bv, cutoff_peak=2450.0 if is_climax else 1900.0, res_q=2.8, grit=1.50)
                add_mono_panned(dry, t0 + s8 * (beat * 0.5), bs, 0.36, 0.0)

        # 4. High-Octane Double-Kick Electronic-Rock Boss Drums
        if b_i in (4, 16):
            mix_drum(dry, t0, "crash_swell", 0.34, 0.30, seed=700 + b_i)
            mix_drum(rev_send, t0, "crash_swell", 0.30, -0.30, seed=700 + b_i)
        if is_break:
            mix_drum(dry, t0, "kick", 0.46, 0.0)
            mix_drum(dry, t0 + 2.0 * beat, "snare", 0.40, -0.06)
            if b_i == 15:
                for ti, t_off in enumerate((2.0, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    mix_drum(dry, t0 + t_off * beat, "snare" if ti >= 3 else "tom", 0.42 + ti * 0.02, -0.40 + ti * 0.14)
        else:
            for s16 in range(16):
                st = t0 + s16 * (beat * 0.25)
                if s16 in (0, 3, 6, 8, 10) or (is_climax and s16 == 14):
                    mix_drum(dry, st, "kick", (0.58 if s16 in (0, 8) else 0.42) * (0.72 if is_intro else 1.0), 0.0)
                if s16 in (4, 12) and not is_intro:
                    mix_drum(dry, st, "snare", 0.52, -0.06)
                    mix_drum(rev_send, st, "snare", 0.22, 0.10)
                if s16 % 2 == 0:
                    mix_drum(dry, st, "hat_o" if s16 == 14 else "hat_c", 0.24 if s16 % 4 == 0 else 0.15, -0.25 if s16 % 4 == 0 else 0.25)
            if b_i in (3, 11, 23):
                for ti, t_off in enumerate((2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    mix_drum(dry, t0 + t_off * beat, "tom" if ti % 2 == 0 else "snare", 0.48, -0.45 + ti * 0.18)

    # 5. Biting Dual-Detuned Boss Lead Melody (D Phrygian Dominant / Harmonic Minor!)
    melody_raw = [
        # Section A (Bars 4..11)
        (4, 0.0, 1.0, 74, 0.96), (4, 1.0, 0.5, 77, 0.92), (4, 1.5, 1.0, 81, 0.98), (4, 2.5, 1.25, 79, 0.92),
        (5, 0.0, 1.5, 77, 0.94), (5, 1.5, 0.5, 74, 0.90), (5, 2.0, 2.0, 70, 0.92),
        (6, 0.0, 1.0, 74, 0.92), (6, 1.0, 0.5, 76, 0.90), (6, 1.5, 1.0, 79, 0.96), (6, 2.5, 1.5, 76, 0.92),
        (7, 0.0, 2.5, 73, 0.98), (7, 3.0, 1.0, 76, 0.92),
        (8, 0.0, 1.5, 77, 0.96), (8, 1.5, 0.5, 81, 0.96), (8, 2.0, 1.0, 86, 1.00), (8, 3.0, 1.0, 81, 0.94),
        (9, 0.0, 1.5, 82, 0.98), (9, 1.5, 0.5, 79, 0.92), (9, 2.0, 2.0, 75, 0.94),
        (10, 0.0, 1.0, 79, 0.94), (10, 1.0, 0.5, 77, 0.90), (10, 1.5, 1.0, 74, 0.92), (10, 2.5, 1.5, 79, 0.94),
        (11, 0.0, 3.0, 81, 1.00),
        # Section B (Bars 16..23): Blazing Climax!
        (16, 0.0, 1.5, 86, 1.00), (16, 1.5, 0.5, 81, 0.94), (16, 2.0, 2.0, 82, 0.98),
        (17, 0.0, 1.5, 82, 0.98), (17, 1.5, 0.5, 81, 0.94), (17, 2.0, 2.0, 77, 0.94),
        (18, 0.0, 1.0, 79, 0.96), (18, 1.0, 1.0, 84, 1.00), (18, 2.0, 2.0, 82, 0.98),
        (19, 0.0, 1.5, 81, 0.98), (19, 1.5, 0.5, 77, 0.92), (19, 2.0, 2.0, 74, 0.94),
        (20, 0.0, 1.5, 75, 0.96), (20, 1.5, 0.5, 79, 0.96), (20, 2.0, 2.0, 82, 1.00),
        (21, 0.0, 1.5, 79, 0.94), (21, 1.5, 0.5, 77, 0.92), (21, 2.0, 2.0, 74, 0.92),
        (22, 0.0, 2.0, 76, 0.96), (22, 2.0, 2.0, 81, 0.98),
        (23, 0.0, 2.5, 85, 1.00), (23, 2.5, 0.75, 81, 0.94), (23, 3.25, 0.75, 79, 0.92),
    ]
    lead = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw], total_len, style="boss_lead", pan=0.0)
    dry += lead * 0.42
    dly_send += lead * 0.22
    rev_send += lead * 0.26

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=1.55, reverb_wet=0.28, delay_wet=0.24, target_rms=0.180, seed=1060,
    )
    return master, {"id": "bgm_boss", "title": "Cuồng Nộ Huyết Nguyệt (Boss)", "bpm": bpm, "key": "D Phrygian Dom / Harm.Min"}


def compose_boss_empress_radiant() -> tuple[np.ndarray, dict]:
    """
    Track 7: "Thánh Chiến Quang Tinh" (1.4 Hardmode, Prismatic & Phase-3 Climax — 'Empress of Light' Vibe!)
    170 BPM | 32 Bars (45.18s) | C# Minor <-> E Major -> C# Major Radiant Picardy Lift!
    Features blindingly fast cascading 16th prismatic synth arpeggios, grand Operatic 3-Formant Choir,
    orchestral strings/brass, and a triumphant 170 BPM reprise of the Aetherfall Leitmotif!
    """
    bpm = 170.0
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = 32
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(3.8 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    # 32-Bar Operatic Bullet-Hell Ballet:
    # Bars 0-3  : Sparkling Prismatic Arpeggio & Choir Prelude (Breathing Entry!)
    # Bars 4-15 : Section A — C#m <-> E Major Radiant Surge!
    # Bars 16-19: Celestial Half-Time Choir Breakdown!
    # Bars 20-31: Section B — Parallel C# Major Picardy Triumph & 170 BPM Aetherfall Leitmotif Climax!
    chords = [
        # Prelude (Bars 0..3)
        (37, [49, 56, 61, 64], [68, 73, 76, 80, 85, 80, 76, 73], "ahh"),  # 0: C#m
        (45, [52, 57, 61, 64], [69, 73, 76, 81, 85, 81, 76, 73], "ahh"),  # 1: A
        (40, [52, 56, 59, 64], [71, 76, 80, 83, 88, 83, 80, 76], "ahh"),  # 2: E
        (47, [54, 59, 63, 66], [71, 75, 78, 83, 87, 83, 78, 75], "ehh"),  # 3: B
        # Section A (Bars 4..15): Blinding Bullet-Hell Grace
        (37, [49, 56, 61, 64], [68, 73, 76, 80, 85, 80, 76, 73], "ahh"),  # 4: C#m
        (45, [52, 57, 61, 64], [69, 73, 76, 81, 85, 81, 76, 73], "ahh"),  # 5: A
        (40, [52, 56, 59, 64], [71, 76, 80, 83, 88, 83, 80, 76], "ahh"),  # 6: E
        (47, [54, 59, 63, 66], [71, 75, 78, 83, 87, 83, 78, 75], "ohh"),  # 7: B
        (45, [52, 57, 61, 64], [73, 76, 81, 85, 88, 85, 81, 76], "ahh"),  # 8: A
        (47, [54, 59, 63, 66], [75, 78, 83, 87, 90, 87, 83, 78], "ahh"),  # 9: B
        (44, [51, 56, 60, 63], [72, 75, 80, 84, 87, 84, 80, 75], "ehh"),  # 10: G#7 (dominant lift!)
        (37, [49, 56, 61, 64], [73, 76, 80, 85, 88, 85, 80, 76], "ahh"),  # 11: C#m
        (42, [49, 54, 57, 61], [69, 73, 78, 81, 85, 81, 78, 73], "ohh"),  # 12: F#m
        (45, [52, 57, 61, 64], [69, 73, 76, 81, 85, 81, 76, 73], "ahh"),  # 13: A
        (47, [54, 59, 63, 66], [71, 75, 78, 83, 87, 83, 78, 75], "ahh"),  # 14: B
        (44, [51, 56, 60, 66], [72, 75, 78, 80, 84, 80, 78, 75], "ahh"),  # 15: G#7
        # Celestial Choir Breakdown (Bars 16..19)
        (45, [52, 57, 61, 68], [73, 76, 80, 85, 88, 85, 80, 76], "ahh"),  # 16: Amaj7
        (47, [54, 59, 63, 68], [75, 78, 80, 83, 87, 83, 80, 78], "ohh"),  # 17: B6
        (37, [49, 56, 61, 64], [73, 76, 80, 85, 88, 85, 80, 76], "ahh"),  # 18: C#m
        (44, [51, 56, 61, 63], [73, 75, 80, 85, 87, 85, 80, 75], "ahh"),  # 19: G#sus4 -> G#7 Picardy launch!
        # Section B (Bars 20..31): RADIANT C# MAJOR PICARDY TRIUMPH (Empress of Light Euphoria!)
        (37, [49, 56, 61, 65], [73, 77, 80, 85, 89, 85, 80, 77], "ahh"),  # 20: C# Major!
        (44, [51, 56, 60, 63], [75, 80, 84, 87, 92, 87, 84, 80], "ahh"),  # 21: G# Major!
        (46, [53, 58, 61, 65], [73, 77, 82, 85, 89, 85, 82, 77], "ohh"),  # 22: A#m
        (42, [54, 58, 61, 65], [73, 78, 82, 85, 89, 85, 82, 78], "ahh"),  # 23: F#maj7
        (45, [52, 57, 61, 64], [73, 76, 81, 85, 88, 85, 81, 76], "ehh"),  # 24: A (borrowed bVI!)
        (47, [54, 59, 63, 66], [75, 78, 83, 87, 90, 87, 83, 78], "ahh"),  # 25: B (borrowed bVII!)
        (37, [49, 56, 61, 65], [73, 77, 80, 85, 89, 85, 80, 77], "ahh"),  # 26: C# Major!
        (44, [51, 56, 60, 63], [75, 80, 84, 87, 92, 87, 84, 80], "ahh"),  # 27: G#
        (42, [54, 58, 61, 65], [73, 78, 82, 85, 89, 85, 82, 78], "ahh"),  # 28: F#maj7
        (45, [52, 57, 61, 64], [73, 76, 81, 85, 88, 85, 81, 76], "ahh"),  # 29: A (chromatic lift!)
        (47, [54, 59, 63, 66], [75, 78, 83, 87, 90, 87, 83, 78], "ahh"),  # 30: B
        (44, [51, 56, 60, 66], [75, 78, 80, 84, 87, 84, 80, 75], "ahh"),  # 31: G#7 -> seamless loop to Bar 0!
    ]

    for b_i, (bass_m, pad_v, arp_ns, vow) in enumerate(chords):
        t0 = b_i * bar
        is_prelude = b_i < 4
        is_break = 16 <= b_i <= 19
        is_triumph = b_i >= 20
        dyn = 0.65 if (is_prelude or is_break) else (0.94 if not is_triumph else 1.06)

        # 1. Grand Operatic 3-Formant Choir Ensemble (every 2 bars for flowing vocal legato!)
        if b_i % 2 == 0 or is_break:
            ch = synth_formant_choir(pad_v, bar * (2.0 if (b_i % 2 == 0 and not is_break) else 1.0), vowel=vow, width=0.88, attack_s=0.35, release_s=0.65)
            add_stereo(dry, t0, ch, 0.22 * dyn)
            add_stereo(rev_send, t0, ch, 0.30 * dyn)

        # 2. Hyper-Fast Cascading 16th-Note Prismatic Arpeggios (signature 1.4 Empress of Light cascades!)
        n_steps = 8 if is_prelude else 16
        step_dt = bar / float(n_steps)
        for sk in range(n_steps):
            st_t = t0 + sk * step_dt
            nm = arp_ns[sk % len(arp_ns)] + (12 if (sk >= 8 and is_triumph) else 0)
            pan_a = -0.82 + (sk / max(1.0, float(n_steps - 1))) * 1.64 * (1.0 if b_i % 2 == 0 else -1.0)
            if sk % 2 == 0:
                cb = synth_crystal_bell(nm, dur_s=0.22, vel=0.68 * dyn)
                add_mono_panned(dry, st_t, cb, 0.14, pan_a)
                add_mono_panned(dly_send, st_t, cb, 0.20, pan_a)
            else:
                bl = synth_terraria_bleep(nm, dur_s=0.09, vel=0.58 * dyn, duty=0.25)
                add_mono_panned(dry, st_t, bl, 0.12, -pan_a)
                add_mono_panned(dly_send, st_t, bl, 0.16, -pan_a)

        # 3. Driving Symphonic Strings/Brass Stabs + Octave-Pumping Bass
        if not is_prelude and not is_break:
            for sb in (0.0, 1.5, 3.0):
                st_b = synth_spiccato_brass_strings(pad_v, dur_s=0.32 * beat, vel=0.84 if sb == 0.0 else 0.66)
                add_stereo(dry, t0 + sb * beat, st_b, 0.22)
                add_stereo(rev_send, t0 + sb * beat, st_b, 0.22)
            for s8 in range(8):
                bm = bass_m + (12 if s8 % 2 == 1 else 0)
                bs = synth_hornet_bass(bm, beat * 0.42, vel=0.96 if s8 in (0, 4) else 0.78, cutoff_peak=2200.0, res_q=2.3, grit=1.32)
                add_mono_panned(dry, t0 + s8 * (beat * 0.5), bs, 0.34, 0.0)
        elif b_i in (2, 3, 18, 19):
            bs = synth_hornet_bass(bass_m, bar * 0.9, vel=0.72, cutoff_peak=1100.0, res_q=1.8, grit=1.15)
            add_mono_panned(dry, t0, bs, 0.26, 0.0)

        # 4. 170 BPM Double-Kick Rock-Orchestral Drums (drops out on Prelude & Breakdown!)
        if b_i in (4, 20):
            mix_drum(dry, t0, "crash_swell", 0.36, 0.32, seed=800 + b_i)
            mix_drum(rev_send, t0, "crash_swell", 0.32, -0.32, seed=800 + b_i)
            add_mono_panned(dry, t0, synth_timpani(bass_m, 0.85), 0.36, 0.0)
        if not is_prelude and not is_break:
            for s16 in range(16):
                st = t0 + s16 * (beat * 0.25)
                if s16 in (0, 2, 6, 8, 10) or (is_triumph and s16 == 14):
                    mix_drum(dry, st, "kick", 0.54 if s16 in (0, 8) else 0.38, 0.0)
                if s16 in (4, 12):
                    mix_drum(dry, st, "snare", 0.50, -0.05)
                    mix_drum(rev_send, st, "snare", 0.22, 0.08)
                if s16 % 2 == 0:
                    mix_drum(dry, st, "hat_o" if s16 == 14 else "hat_c", 0.22 if s16 % 4 == 0 else 0.14, 0.25 if s16 % 4 == 0 else -0.25)
            if b_i in (15, 31):
                for ti, t_off in enumerate((2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    mix_drum(dry, t0 + t_off * beat, "tom" if ti % 2 == 0 else "snare", 0.48, -0.45 + ti * 0.18)
        elif b_i in (3, 19):
            for ti, t_off in enumerate((2.0, 2.5, 3.0, 3.25, 3.5, 3.75)):
                mix_drum(dry, t0 + t_off * beat, "snare" if ti >= 2 else "tom", 0.32 + ti * 0.04, -0.35 + ti * 0.14)

    # 5. Soaring Heroic Empress Lead Melody (reprises Aetherfall Leitmotif in C# Major Triumph at Bar 20!)
    melody_raw = [
        # Section A (Bars 4..15): Radiant C# Minor -> E Major Ballet
        (4, 0.0, 1.5, 80, 0.96), (4, 1.5, 0.5, 83, 0.92), (4, 2.0, 2.0, 85, 0.98),
        (5, 0.0, 1.5, 83, 0.94), (5, 1.5, 0.5, 80, 0.90), (5, 2.0, 2.0, 76, 0.92),
        (6, 0.0, 1.5, 80, 0.96), (6, 1.5, 0.5, 83, 0.94), (6, 2.0, 2.0, 88, 1.00),
        (7, 0.0, 2.5, 87, 0.98), (7, 2.5, 1.5, 83, 0.92),
        (8, 0.0, 1.5, 85, 0.98), (8, 1.5, 0.5, 88, 0.96), (8, 2.0, 2.0, 85, 0.96),
        (9, 0.0, 1.5, 83, 0.96), (9, 1.5, 0.5, 87, 0.96), (9, 2.0, 2.0, 90, 1.00),
        (10, 0.0, 2.0, 87, 0.98), (10, 2.0, 2.0, 84, 0.98),
        (11, 0.0, 3.25, 85, 1.00),
        (12, 0.0, 1.5, 81, 0.94), (12, 1.5, 0.5, 85, 0.94), (12, 2.0, 2.0, 88, 0.98),
        (13, 0.0, 1.5, 85, 0.96), (13, 1.5, 0.5, 83, 0.92), (13, 2.0, 2.0, 81, 0.94),
        (14, 0.0, 1.5, 83, 0.96), (14, 1.5, 0.5, 85, 0.94), (14, 2.0, 2.0, 87, 0.98),
        (15, 0.0, 3.0, 84, 0.98),
        # Section B (Bars 20..31): C# MAJOR PICARDY TRIUMPH — Aetherfall Leitmotif (C# -> F -> G# -> F# -> F -> D# -> C#)!
        (20, 0.0, 1.0, 85, 1.00), (20, 1.0, 1.0, 89, 1.00), (20, 2.0, 2.0, 92, 1.00),
        (21, 0.0, 1.5, 90, 0.98), (21, 1.5, 0.5, 89, 0.94), (21, 2.0, 2.0, 87, 0.96),
        (22, 0.0, 1.5, 85, 0.96), (22, 1.5, 0.5, 87, 0.94), (22, 2.0, 2.0, 89, 0.98),
        (23, 0.0, 2.5, 85, 0.96), (23, 2.5, 1.5, 82, 0.92),
        (24, 0.0, 1.5, 85, 0.98), (24, 1.5, 0.5, 88, 0.98), (24, 2.0, 2.0, 93, 1.00),
        (25, 0.0, 1.5, 90, 0.98), (25, 1.5, 0.5, 87, 0.94), (25, 2.0, 2.0, 90, 0.98),
        (26, 0.0, 1.5, 89, 1.00), (26, 1.5, 0.5, 92, 1.00), (26, 2.0, 2.0, 97, 1.00),
        (27, 0.0, 2.5, 92, 0.98), (27, 2.5, 1.5, 87, 0.94),
        (28, 0.0, 1.5, 85, 0.98), (28, 1.5, 0.5, 89, 0.96), (28, 2.0, 2.0, 90, 0.98),
        (29, 0.0, 1.5, 88, 0.98), (29, 1.5, 0.5, 85, 0.94), (29, 2.0, 2.0, 88, 0.98),
        (30, 0.0, 2.0, 90, 1.00), (30, 2.0, 2.0, 87, 0.98),
        (31, 0.0, 3.0, 84, 1.00),
    ]
    lead = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw], total_len, style="empress_lead", pan=0.0)
    dry += lead * 0.40
    dly_send += lead * 0.24
    rev_send += lead * 0.30

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=1.75, reverb_wet=0.30, delay_wet=0.26, target_rms=0.175, seed=1070,
    )
    return master, {"id": "bgm_boss_empress", "title": "Thánh Chiến Quang Tinh (Seraphina)", "bpm": bpm, "key": "C#m <-> E / C# Maj"}


def _build_boss_theme_engine(
    track_id: str,
    title: str,
    key_label: str,
    bpm: float,
    chords: Sequence[tuple[int, Sequence[int], Sequence[int], str]],
    melody_raw: Sequence[tuple[int, float, float, int, float]],
    lead_style: str,
    flavor: str,
    seed: int,
) -> tuple[np.ndarray, dict]:
    """Unified studio-grade multi-section Terraria 1.4 Boss Synthesizer with 7 distinct orchestration flavors."""
    beat = 60.0 / bpm
    bar = beat * 4.0
    n_bars = len(chords)
    loop_samples = int(round(n_bars * bar * SR))
    total_len = loop_samples + int(3.8 * SR)

    dry = np.zeros((total_len, 2), dtype=np.float32)
    dly_send = np.zeros((total_len, 2), dtype=np.float32)
    rev_send = np.zeros((total_len, 2), dtype=np.float32)

    break_start = 12 if n_bars == 24 else 16
    break_end = break_start + 3

    for b_i, (bass_m, pad_v, arp_ns, vow) in enumerate(chords):
        t0 = b_i * bar
        is_intro = b_i < 4
        is_break = break_start <= b_i <= break_end
        is_climax = b_i > break_end
        dyn = 0.62 if (is_intro or is_break) else (0.94 if not is_climax else 1.06)

        # 1. Flavor-specific Harmonic Bed (Choir / Brass / Analog Filter Sweep / Pizzicato / Harp)
        if is_break:
            u_b = (b_i - break_start) / 4.0
            pad = synth_analog_pad(pad_v, bar, cutoff_start=520.0 + u_b * 1800.0, cutoff_end=1150.0 + u_b * 2600.0, res_q=2.4, width=0.86)
            add_stereo(dry, t0, pad, 0.22)
            add_stereo(rev_send, t0, pad, 0.28)
            ch = synth_formant_choir(pad_v, bar, vowel=vow, width=0.88, attack_s=0.28, release_s=0.55)
            add_stereo(dry, t0, ch, 0.21)
            add_stereo(rev_send, t0, ch, 0.28)
        else:
            if flavor in ("crypt", "abyss_eclipse", "cosmic_final", "carnival") and (b_i % 2 == 0 or is_climax):
                ch = synth_formant_choir(pad_v, bar * (2.0 if b_i % 2 == 0 else 1.0), vowel=vow, width=0.88, attack_s=0.30, release_s=0.60)
                add_stereo(dry, t0, ch, 0.19 * dyn)
                add_stereo(rev_send, t0, ch, 0.26 * dyn)
            if not is_intro:
                stab_beats = (0.0, 1.5, 3.0) if flavor in ("royal", "clockwork", "cosmic_final") else (0.0, 2.0, 3.5)
                for sb in stab_beats:
                    st_sig = synth_spiccato_brass_strings(pad_v, dur_s=0.30 * beat, vel=(0.86 if sb == 0.0 else 0.66) * dyn)
                    add_stereo(dry, t0 + sb * beat, st_sig, 0.23)
                    add_stereo(rev_send, t0 + sb * beat, st_sig, 0.20)
            if b_i % 2 == 0 or is_climax:
                add_mono_panned(dry, t0, synth_timpani(bass_m, 0.80 * dyn), 0.34, -0.20 if b_i % 2 == 0 else 0.20)

        # 2. Flavor-specific Signature Arpeggios / Counter-Riffs!
        n_arp = 16 if (flavor in ("clockwork", "cosmic_final", "wild_hive") and not is_intro) else 8
        arp_dt = bar / float(n_arp)
        for ak in range(n_arp):
            st_t = t0 + ak * arp_dt
            nm = arp_ns[ak % len(arp_ns)] + (12 if (ak >= 8 and is_climax and flavor == "cosmic_final") else 0)
            pan_a = -0.78 + (ak / max(1.0, float(n_arp - 1))) * 1.56 * (1.0 if b_i % 2 == 0 else -1.0)
            if flavor == "royal":
                if ak % 2 == 0:
                    pz = synth_pizzicato_strings(nm - 12, dur_s=0.30, vel=0.78 * dyn)
                    add_mono_panned(dry, st_t, pz, 0.22, pan_a)
                cb = synth_crystal_bell(nm, dur_s=0.28, vel=0.72 * dyn)
                add_mono_panned(dry, st_t, cb, 0.14, -pan_a * 0.8)
                add_mono_panned(dly_send, st_t, cb, 0.18, -pan_a)
            elif flavor == "crypt":
                if ak == 0:
                    bell = synth_crystal_bell(pad_v[-1] - 12, dur_s=0.95, vel=0.92 * dyn)
                    add_mono_panned(dry, st_t, bell, 0.20, -0.35 if b_i % 2 == 0 else 0.35)
                    add_mono_panned(rev_send, st_t, bell, 0.30, 0.35 if b_i % 2 == 0 else -0.35)
                bl = synth_terraria_bleep(nm, dur_s=0.11, vel=0.66 * dyn, chirp_semi=-3.0 if ak % 3 == 0 else 0.0, duty=0.18)
                add_mono_panned(dry, st_t, bl, 0.15, pan_a)
                add_mono_panned(dly_send, st_t, bl, 0.22, pan_a)
            elif flavor == "wild_hive":
                if ak % 2 == 0:
                    pz = synth_pizzicato_strings(nm - 12, dur_s=0.22, vel=0.74 * dyn)
                    add_mono_panned(dry, st_t, pz, 0.18, pan_a)
                bl = synth_terraria_bleep(nm, dur_s=0.085, vel=0.68 * dyn, chirp_semi=2.0 if ak % 4 == 0 else 0.0, duty=0.16)
                add_mono_panned(dry, st_t, bl, 0.15, -pan_a)
                add_mono_panned(dly_send, st_t, bl, 0.16, -pan_a)
            elif flavor == "clockwork":
                if ak % 2 == 0:
                    cb = synth_crystal_bell(nm + (12 if ak % 4 == 0 else 0), dur_s=0.18, vel=0.68 * dyn)
                    add_mono_panned(dry, st_t, cb, 0.16, pan_a)
                    add_mono_panned(dly_send, st_t, cb, 0.18, pan_a)
                else:
                    bl = synth_terraria_bleep(nm, dur_s=0.075, vel=0.58 * dyn, duty=0.22)
                    add_mono_panned(dry, st_t, bl, 0.13, -pan_a)
            elif flavor == "abyss_eclipse":
                hp = synth_nylon_harp(nm, dur_s=0.45, vel=0.80 * dyn)
                add_mono_panned(dry, st_t, hp, 0.20, pan_a)
                add_mono_panned(rev_send, st_t, hp, 0.22, -pan_a * 0.6)
                if ak % 2 == 1:
                    bl = synth_terraria_bleep(nm + 12, dur_s=0.10, vel=0.50 * dyn, duty=0.28)
                    add_mono_panned(dly_send, st_t, bl, 0.18, -pan_a)
            elif flavor == "carnival":
                cb = synth_crystal_bell(nm, dur_s=0.24, vel=0.76 * dyn)
                hp = synth_nylon_harp(nm - 12, dur_s=0.26, vel=0.72 * dyn)
                add_mono_panned(dry, st_t, cb, 0.15, pan_a)
                add_mono_panned(dry, st_t, hp, 0.18, -pan_a * 0.7)
                add_mono_panned(dly_send, st_t, cb, 0.18, pan_a)
            else:  # cosmic_final
                if ak % 2 == 0:
                    cb = synth_crystal_bell(nm, dur_s=0.24, vel=0.72 * dyn)
                    add_mono_panned(dry, st_t, cb, 0.15, pan_a)
                    add_mono_panned(dly_send, st_t, cb, 0.22, pan_a)
                else:
                    bl = synth_terraria_bleep(nm, dur_s=0.09, vel=0.62 * dyn, duty=0.24)
                    add_mono_panned(dry, st_t, bl, 0.13, -pan_a)
                    add_mono_panned(dly_send, st_t, bl, 0.18, -pan_a)

        # 3. Resonant Bass Ostinato (pauses first 2 bars of breakdown for dynamic contrast!)
        if not (break_start <= b_i <= break_start + 1):
            grit_v = 1.52 if flavor in ("clockwork", "wild_hive", "cosmic_final") else 1.32
            cut_v = 2350.0 if is_climax else 1780.0
            for s8 in range(8):
                bm = bass_m + (12 if s8 in (1, 3, 5, 7) else (7 if (flavor == "carnival" and s8 == 6) else 0))
                bv = (0.98 if s8 in (0, 4) else 0.78) * (0.72 if is_intro else 1.0)
                bs = synth_hornet_bass(bm, beat * 0.43, vel=bv, cutoff_peak=cut_v, res_q=2.5, grit=grit_v)
                add_mono_panned(dry, t0 + s8 * (beat * 0.5), bs, 0.34, 0.0)

        # 4. Flavor-Specific Hybrid Drums!
        if b_i in (4, break_end + 1):
            mix_drum(dry, t0, "crash_swell", 0.35, 0.30, seed=seed + b_i)
            mix_drum(rev_send, t0, "crash_swell", 0.30, -0.30, seed=seed + b_i)
        if is_break:
            mix_drum(dry, t0, "kick", 0.44, 0.0)
            mix_drum(dry, t0 + 2.0 * beat, "rim" if flavor in ("clockwork", "crypt") else "snare", 0.36, -0.08)
            if b_i == break_end:
                for ti, t_off in enumerate((2.0, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    mix_drum(dry, t0 + t_off * beat, "snare" if ti >= 3 else "tom", 0.40 + ti * 0.02, -0.40 + ti * 0.14)
        else:
            for s16 in range(16):
                st = t0 + s16 * (beat * 0.25)
                kick_pat = (0, 3, 6, 8, 10, 14) if flavor in ("cosmic_final", "clockwork") else ((0, 4, 8, 12) if flavor == "carnival" else (0, 3, 8, 10, 14))
                if s16 in kick_pat and (not is_intro or s16 in (0, 8)):
                    mix_drum(dry, st, "kick", (0.56 if s16 in (0, 8) else 0.38) * (0.74 if is_intro else 1.0), 0.0)
                if s16 in (4, 12) and not is_intro:
                    mix_drum(dry, st, "snare", 0.50, -0.05)
                    mix_drum(rev_send, st, "snare", 0.22, 0.10)
                if flavor == "clockwork" and s16 % 2 == 1:
                    mix_drum(dry, st, "rim", 0.28 * dyn, -0.42 if s16 % 4 == 1 else 0.42)
                if flavor == "wild_hive" and s16 in (2, 7, 11, 15) and not is_intro:
                    mix_drum(dry, st, "tom", 0.36, -0.46 if s16 in (2, 11) else 0.46)
                if s16 % 2 == 0:
                    mix_drum(dry, st, "hat_o" if s16 == 14 else "hat_c", 0.22 if s16 % 4 == 0 else 0.14, 0.24 if s16 % 4 == 0 else -0.24)
            if b_i in (3, break_start - 1, n_bars - 1):
                for ti, t_off in enumerate((2.5, 2.75, 3.0, 3.25, 3.5, 3.75)):
                    mix_drum(dry, t0 + t_off * beat, "tom" if ti % 2 == 0 else "snare", 0.46, -0.44 + ti * 0.18)

    # 5. Expressive Lead Melody!
    lead = render_expressive_lead([(b_i * bar + bo * beat, db * beat, mn, vl) for b_i, bo, db, mn, vl in melody_raw], total_len, style=lead_style, pan=0.0)
    dry += lead * 0.42
    dly_send += lead * 0.23
    rev_send += lead * 0.28

    master = master_and_wrap_loop(
        dry, dly_send, rev_send, loop_samples, bpm,
        reverb_rt60=1.70, reverb_wet=0.29, delay_wet=0.25, target_rms=0.174, seed=seed,
    )
    return master, {"id": track_id, "title": title, "bpm": bpm, "key": key_label}


def compose_boss_royal() -> tuple[np.ndarray, dict]:
    """Track 8: 'Vương Triều Lăng Kính' (148 BPM, 24 Bars = 38.92s, G Mixolydian / Lydian — S1 Gelora & E1 Hanami)."""
    prog_8 = [
        (43, [55, 59, 62, 67], [67, 71, 74, 79, 83, 79, 74, 71], "ahh"),  # G
        (41, [53, 57, 60, 65], [65, 69, 72, 77, 81, 77, 72, 69], "ahh"),  # F (Mixolydian bVII!)
        (48, [55, 60, 64, 67], [67, 72, 76, 79, 84, 79, 76, 72], "ahh"),  # C
        (45, [57, 62, 66, 69], [69, 74, 78, 81, 86, 81, 78, 74], "ehh"),  # D/A
        (40, [52, 55, 59, 64], [64, 67, 71, 76, 79, 76, 71, 67], "ohh"),  # Em
        (48, [55, 60, 64, 67], [67, 72, 76, 79, 84, 79, 76, 72], "ahh"),  # C
        (39, [51, 55, 58, 62], [63, 67, 70, 74, 79, 74, 70, 67], "ohh"),  # Ebmaj7 (chromatic mediant!)
        (38, [50, 57, 62, 66], [66, 69, 74, 78, 81, 78, 74, 69], "ahh"),  # D7
    ]
    chords = prog_8[:4] + prog_8 + prog_8[4:] + prog_8
    mel = [
        (4, 0.0, 1.0, 79, 0.94), (4, 1.0, 0.5, 81, 0.90), (4, 1.5, 1.0, 83, 0.98), (4, 2.5, 1.5, 79, 0.92),
        (5, 0.0, 1.5, 77, 0.94), (5, 1.5, 0.5, 79, 0.90), (5, 2.0, 2.0, 81, 0.96),
        (6, 0.0, 1.0, 84, 0.98), (6, 1.0, 1.0, 83, 0.94), (6, 2.0, 2.0, 79, 0.92),
        (7, 0.0, 2.5, 78, 0.96), (7, 2.5, 1.5, 74, 0.90),
        (8, 0.0, 1.5, 76, 0.94), (8, 1.5, 0.5, 79, 0.94), (8, 2.0, 2.0, 83, 0.98),
        (9, 0.0, 1.5, 84, 0.98), (9, 1.5, 0.5, 83, 0.94), (9, 2.0, 2.0, 79, 0.94),
        (10, 0.0, 1.5, 82, 0.98), (10, 1.5, 0.5, 79, 0.92), (10, 2.0, 2.0, 86, 1.00),
        (11, 0.0, 3.0, 81, 0.98),
        (16, 0.0, 1.5, 86, 1.00), (16, 1.5, 0.5, 83, 0.94), (16, 2.0, 2.0, 88, 1.00),
        (17, 0.0, 1.5, 86, 0.98), (17, 1.5, 0.5, 84, 0.94), (17, 2.0, 2.0, 81, 0.94),
        (18, 0.0, 1.5, 84, 0.98), (18, 1.5, 0.5, 83, 0.94), (18, 2.0, 2.0, 79, 0.94),
        (19, 0.0, 2.0, 81, 0.96), (19, 2.0, 2.0, 86, 1.00),
        (20, 0.0, 1.5, 83, 0.98), (20, 1.5, 0.5, 79, 0.92), (20, 2.0, 2.0, 83, 0.98),
        (21, 0.0, 1.5, 84, 0.98), (21, 1.5, 0.5, 86, 0.96), (21, 2.0, 2.0, 88, 1.00),
        (22, 0.0, 1.5, 86, 0.98), (22, 1.5, 0.5, 82, 0.96), (22, 2.0, 2.0, 79, 0.94),
        (23, 0.0, 3.0, 81, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_royal", "Vương Triều Lăng Kính (Gelora/Hanami)", "G Mixolydian / Lydian", 148.0, chords, mel, "pwm_lead", "royal", 2010)


def compose_boss_crypt() -> tuple[np.ndarray, dict]:
    """Track 9: 'Giao Hưởng Cổ Mộ & Tinh Nhãn' (152 BPM, 24 Bars = 37.89s, C Harmonic Minor — S2 Orbis & S3 Ossian)."""
    prog_8 = [
        (36, [48, 55, 60, 63], [60, 63, 67, 72, 75, 72, 67, 63], "ohh"),  # Cm
        (44, [51, 56, 60, 63], [63, 68, 72, 75, 80, 75, 72, 68], "ohh"),  # Ab
        (41, [53, 56, 60, 65], [65, 68, 72, 77, 80, 77, 72, 68], "ehh"),  # Fm
        (43, [50, 55, 59, 65], [62, 67, 71, 74, 79, 74, 71, 67], "ohh"),  # G7
        (36, [48, 55, 60, 63], [60, 63, 67, 72, 75, 72, 67, 63], "ohh"),  # Cm
        (37, [49, 55, 61, 64], [61, 67, 70, 73, 76, 73, 70, 67], "ehh"),  # C#dim7 (Neapolitan!)
        (44, [51, 56, 60, 63], [68, 72, 75, 80, 84, 80, 75, 72], "ohh"),  # Ab
        (43, [50, 55, 59, 62], [67, 71, 74, 79, 83, 79, 74, 71], "ahh"),  # G7
    ]
    chords = prog_8[:4] + prog_8 + prog_8[4:] + prog_8
    mel = [
        (4, 0.0, 1.5, 72, 0.94), (4, 1.5, 0.5, 75, 0.92), (4, 2.0, 2.0, 79, 0.98),
        (5, 0.0, 1.5, 80, 0.98), (5, 1.5, 0.5, 79, 0.92), (5, 2.0, 2.0, 75, 0.94),
        (6, 0.0, 1.5, 77, 0.96), (6, 1.5, 0.5, 75, 0.92), (6, 2.0, 2.0, 72, 0.92),
        (7, 0.0, 2.5, 71, 0.98), (7, 2.5, 1.5, 74, 0.92),
        (8, 0.0, 1.5, 75, 0.96), (8, 1.5, 0.5, 79, 0.96), (8, 2.0, 2.0, 84, 1.00),
        (9, 0.0, 1.5, 83, 0.98), (9, 1.5, 0.5, 79, 0.94), (9, 2.0, 2.0, 76, 0.94),
        (10, 0.0, 1.5, 80, 0.98), (10, 1.5, 0.5, 77, 0.92), (10, 2.0, 2.0, 75, 0.94),
        (11, 0.0, 3.0, 79, 1.00),
        (16, 0.0, 1.5, 84, 1.00), (16, 1.5, 0.5, 83, 0.96), (16, 2.0, 2.0, 79, 0.96),
        (17, 0.0, 1.5, 80, 0.98), (17, 1.5, 0.5, 79, 0.94), (17, 2.0, 2.0, 84, 1.00),
        (18, 0.0, 1.5, 85, 1.00), (18, 1.5, 0.5, 84, 0.96), (18, 2.0, 2.0, 80, 0.96),
        (19, 0.0, 2.5, 79, 0.98), (19, 2.5, 1.5, 74, 0.94),
        (20, 0.0, 1.5, 75, 0.96), (20, 1.5, 0.5, 79, 0.96), (20, 2.0, 2.0, 84, 1.00),
        (21, 0.0, 1.5, 82, 0.98), (21, 1.5, 0.5, 79, 0.94), (21, 2.0, 2.0, 76, 0.94),
        (22, 0.0, 2.0, 80, 0.98), (22, 2.0, 2.0, 77, 0.96),
        (23, 0.0, 3.0, 83, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_crypt", "Giao Hưởng Cổ Mộ & Tinh Nhãn (Orbis/Ossian)", "C Harmonic Minor", 152.0, chords, mel, "cave_synth", "crypt", 2020)


def compose_boss_wild_hive() -> tuple[np.ndarray, dict]:
    """Track 10: 'Thịnh Nộ Rừng Sâu & Vực Xà' (160 BPM, 24 Bars = 36.00s, F# Dorian/Phrygian — Vespera/Ouroboros/Sylvanus)."""
    prog_8 = [
        (42, [54, 57, 61, 66], [66, 69, 73, 78, 81, 78, 73, 69], "ehh"),  # F#m
        (43, [55, 59, 62, 66], [67, 71, 74, 78, 83, 78, 74, 71], "ohh"),  # Gmaj7 (Phrygian bII!)
        (45, [57, 61, 64, 69], [69, 73, 76, 81, 85, 81, 76, 73], "ahh"),  # A
        (47, [59, 62, 66, 69], [71, 74, 78, 81, 86, 81, 78, 74], "ehh"),  # Bm7
        (42, [54, 57, 61, 66], [66, 69, 73, 78, 81, 78, 73, 69], "ehh"),  # F#m
        (40, [52, 55, 59, 64], [64, 67, 71, 76, 79, 76, 71, 67], "ohh"),  # Em
        (38, [50, 54, 57, 62], [62, 66, 69, 74, 78, 74, 69, 66], "ahh"),  # D
        (37, [49, 53, 56, 61], [61, 65, 68, 73, 77, 73, 68, 65], "ehh"),  # C#7
    ]
    chords = prog_8[:4] + prog_8 + prog_8[4:] + prog_8
    mel = [
        (4, 0.0, 1.0, 78, 0.96), (4, 1.0, 0.5, 81, 0.94), (4, 1.5, 1.0, 85, 0.98), (4, 2.5, 1.5, 81, 0.94),
        (5, 0.0, 1.5, 83, 0.98), (5, 1.5, 0.5, 79, 0.92), (5, 2.0, 2.0, 78, 0.94),
        (6, 0.0, 1.0, 81, 0.96), (6, 1.0, 1.0, 85, 0.98), (6, 2.0, 2.0, 88, 1.00),
        (7, 0.0, 2.5, 86, 0.98), (7, 2.5, 1.5, 83, 0.92),
        (8, 0.0, 1.5, 85, 0.98), (8, 1.5, 0.5, 81, 0.94), (8, 2.0, 2.0, 78, 0.94),
        (9, 0.0, 1.5, 79, 0.96), (9, 1.5, 0.5, 76, 0.92), (9, 2.0, 2.0, 83, 0.98),
        (10, 0.0, 1.5, 81, 0.96), (10, 1.5, 0.5, 78, 0.92), (10, 2.0, 2.0, 74, 0.94),
        (11, 0.0, 3.0, 77, 0.98),
        (16, 0.0, 1.0, 85, 1.00), (16, 1.0, 1.0, 88, 1.00), (16, 2.0, 2.0, 90, 1.00),
        (17, 0.0, 1.5, 86, 0.98), (17, 1.5, 0.5, 83, 0.94), (17, 2.0, 2.0, 79, 0.94),
        (18, 0.0, 1.5, 81, 0.96), (18, 1.5, 0.5, 85, 0.96), (18, 2.0, 2.0, 88, 1.00),
        (19, 0.0, 2.0, 86, 0.98), (19, 2.0, 2.0, 83, 0.96),
        (20, 0.0, 1.5, 85, 0.98), (20, 1.5, 0.5, 81, 0.94), (20, 2.0, 2.0, 90, 1.00),
        (21, 0.0, 1.5, 88, 0.98), (21, 1.5, 0.5, 86, 0.94), (21, 2.0, 2.0, 83, 0.96),
        (22, 0.0, 2.0, 86, 0.98), (22, 2.0, 2.0, 81, 0.96),
        (23, 0.0, 3.0, 85, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_wild_hive", "Thịnh Nộ Rừng Sâu & Vực Xà (Vespera/Ouroboros/Sylvanus)", "F# Dorian / Phrygian", 160.0, chords, mel, "boss_lead", "wild_hive", 2030)


def compose_boss_clockwork() -> tuple[np.ndarray, dict]:
    """Track 11: 'Bánh Răng Thời Không' (164 BPM, 24 Bars = 35.12s, A Minor Chromatic Industrial — Chrono Twins & Skydrake)."""
    prog_8 = [
        (45, [57, 60, 64, 69], [69, 72, 76, 81, 84, 81, 76, 72], "ehh"),  # Am
        (43, [55, 59, 62, 67], [67, 71, 74, 79, 83, 79, 74, 71], "ahh"),  # G
        (41, [53, 57, 60, 64], [65, 69, 72, 76, 81, 76, 72, 69], "ahh"),  # Fmaj7
        (40, [52, 56, 59, 64], [64, 68, 71, 76, 80, 76, 71, 68], "ehh"),  # E7
        (45, [57, 60, 64, 69], [69, 72, 76, 81, 84, 81, 76, 72], "ehh"),  # Am
        (42, [54, 57, 60, 66], [66, 69, 72, 78, 81, 78, 72, 69], "ohh"),  # F#dim7 (clockwork tension!)
        (41, [53, 57, 60, 65], [65, 69, 72, 77, 81, 77, 72, 69], "ahh"),  # F
        (40, [52, 56, 59, 62], [64, 68, 71, 74, 76, 74, 71, 68], "ehh"),  # E7
    ]
    chords = prog_8[:4] + prog_8 + prog_8[4:] + prog_8
    mel = [
        (4, 0.0, 0.75, 81, 0.96), (4, 0.75, 0.75, 84, 0.94), (4, 1.5, 1.0, 88, 1.00), (4, 2.5, 1.5, 84, 0.94),
        (5, 0.0, 1.0, 83, 0.96), (5, 1.0, 1.0, 79, 0.92), (5, 2.0, 2.0, 83, 0.96),
        (6, 0.0, 1.0, 81, 0.96), (6, 1.0, 1.0, 77, 0.92), (6, 2.0, 2.0, 84, 0.98),
        (7, 0.0, 2.5, 80, 0.98), (7, 2.5, 1.5, 76, 0.92),
        (8, 0.0, 1.5, 81, 0.98), (8, 1.5, 0.5, 84, 0.96), (8, 2.0, 2.0, 88, 1.00),
        (9, 0.0, 1.5, 90, 1.00), (9, 1.5, 0.5, 87, 0.96), (9, 2.0, 2.0, 84, 0.96),
        (10, 0.0, 1.5, 86, 0.98), (10, 1.5, 0.5, 84, 0.94), (10, 2.0, 2.0, 81, 0.96),
        (11, 0.0, 3.0, 83, 1.00),
        (16, 0.0, 1.0, 88, 1.00), (16, 1.0, 1.0, 91, 1.00), (16, 2.0, 2.0, 93, 1.00),
        (17, 0.0, 1.5, 91, 0.98), (17, 1.5, 0.5, 88, 0.94), (17, 2.0, 2.0, 86, 0.96),
        (18, 0.0, 1.5, 88, 0.98), (18, 1.5, 0.5, 84, 0.94), (18, 2.0, 2.0, 81, 0.96),
        (19, 0.0, 2.5, 80, 0.98), (19, 2.5, 1.5, 83, 0.94),
        (20, 0.0, 1.5, 84, 0.98), (20, 1.5, 0.5, 88, 0.98), (20, 2.0, 2.0, 93, 1.00),
        (21, 0.0, 1.5, 90, 0.98), (21, 1.5, 0.5, 87, 0.94), (21, 2.0, 2.0, 84, 0.96),
        (22, 0.0, 2.0, 86, 0.98), (22, 2.0, 2.0, 81, 0.96),
        (23, 0.0, 3.0, 88, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_clockwork", "Bánh Răng Thời Không (Chrono/Skydrake)", "A Minor Industrial", 164.0, chords, mel, "boss_lead", "clockwork", 2040)


def compose_boss_abyss_eclipse() -> tuple[np.ndarray, dict]:
    """Track 12: 'Thủy Triều & Nhật Thực Cổ Đại' (158 BPM, 24 Bars = 36.46s, E Phrygian Byzantine — Thalassor/Solaris/Aurea)."""
    prog_8 = [
        (40, [52, 56, 59, 64], [64, 68, 71, 76, 77, 76, 71, 68], "ahh"),  # E (Phrygian Dominant!)
        (41, [53, 57, 60, 65], [65, 69, 72, 77, 81, 77, 72, 69], "ohh"),  # F (bII)
        (43, [55, 59, 62, 65], [67, 71, 74, 77, 79, 77, 74, 71], "ehh"),  # G7
        (41, [53, 57, 60, 64], [65, 69, 72, 76, 81, 76, 72, 69], "ahh"),  # Fmaj7
        (40, [52, 56, 59, 64], [64, 68, 71, 76, 80, 76, 71, 68], "ahh"),  # E
        (38, [50, 53, 57, 62], [62, 65, 69, 74, 77, 74, 69, 65], "ohh"),  # Dm
        (36, [48, 52, 55, 60], [60, 64, 67, 72, 76, 72, 67, 64], "ahh"),  # C
        (41, [53, 57, 60, 65], [65, 69, 72, 76, 77, 76, 72, 69], "ehh"),  # F -> E!
    ]
    chords = prog_8[:4] + prog_8 + prog_8[4:] + prog_8
    mel = [
        (4, 0.0, 1.5, 76, 0.96), (4, 1.5, 0.5, 77, 0.94), (4, 2.0, 2.0, 80, 1.00),
        (5, 0.0, 1.5, 81, 0.98), (5, 1.5, 0.5, 77, 0.92), (5, 2.0, 2.0, 76, 0.94),
        (6, 0.0, 1.5, 79, 0.96), (6, 1.5, 0.5, 77, 0.92), (6, 2.0, 2.0, 74, 0.94),
        (7, 0.0, 2.5, 76, 0.98), (7, 2.5, 1.5, 72, 0.92),
        (8, 0.0, 1.5, 80, 0.98), (8, 1.5, 0.5, 81, 0.96), (8, 2.0, 2.0, 83, 1.00),
        (9, 0.0, 1.5, 81, 0.98), (9, 1.5, 0.5, 77, 0.94), (9, 2.0, 2.0, 74, 0.94),
        (10, 0.0, 1.5, 76, 0.96), (10, 1.5, 0.5, 79, 0.96), (10, 2.0, 2.0, 84, 1.00),
        (11, 0.0, 3.0, 81, 1.00),
        (16, 0.0, 1.5, 88, 1.00), (16, 1.5, 0.5, 83, 0.96), (16, 2.0, 2.0, 80, 0.98),
        (17, 0.0, 1.5, 81, 0.98), (17, 1.5, 0.5, 83, 0.96), (17, 2.0, 2.0, 86, 1.00),
        (18, 0.0, 1.5, 83, 0.98), (18, 1.5, 0.5, 81, 0.94), (18, 2.0, 2.0, 79, 0.94),
        (19, 0.0, 2.0, 81, 0.98), (19, 2.0, 2.0, 77, 0.96),
        (20, 0.0, 1.5, 80, 0.98), (20, 1.5, 0.5, 83, 0.98), (20, 2.0, 2.0, 88, 1.00),
        (21, 0.0, 1.5, 86, 0.98), (21, 1.5, 0.5, 81, 0.94), (21, 2.0, 2.0, 77, 0.94),
        (22, 0.0, 2.0, 79, 0.96), (22, 2.0, 2.0, 84, 0.98),
        (23, 0.0, 3.0, 81, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_abyss_eclipse", "Thủy Triều & Nhật Thực Cổ Đại (Thalassor/Solaris/Aurea)", "E Phrygian Byzantine", 158.0, chords, mel, "empress_lead", "abyss_eclipse", 2050)


def compose_boss_carnival() -> tuple[np.ndarray, dict]:
    """Track 13: 'Vũ Hội Hóa Trang Đêm Hắc Hỏa' (162 BPM, 24 Bars = 35.56s, B Harmonic Minor — E2 Pierrot & E6 Samhain)."""
    prog_8 = [
        (47, [59, 62, 66, 71], [71, 74, 78, 83, 86, 83, 78, 74], "ohh"),  # Bm
        (42, [54, 58, 61, 66], [66, 70, 73, 78, 82, 78, 73, 70], "ehh"),  # F#7
        (43, [55, 59, 62, 67], [67, 71, 74, 79, 83, 79, 74, 71], "ohh"),  # G
        (42, [54, 58, 61, 64], [66, 70, 73, 76, 82, 76, 73, 70], "ehh"),  # F#7
        (40, [52, 55, 59, 64], [64, 67, 71, 76, 79, 76, 71, 67], "ohh"),  # Em
        (47, [59, 62, 66, 71], [71, 74, 78, 83, 86, 83, 78, 74], "ahh"),  # Bm
        (48, [60, 64, 67, 71], [72, 76, 79, 83, 88, 83, 79, 76], "ehh"),  # Cmaj7 (spooky bII!)
        (42, [54, 58, 61, 66], [70, 73, 76, 78, 82, 78, 76, 73], "ohh"),  # F#7
    ]
    chords = prog_8[:4] + prog_8 + prog_8[4:] + prog_8
    mel = [
        (4, 0.0, 1.0, 83, 0.96), (4, 1.0, 0.5, 86, 0.94), (4, 1.5, 1.0, 82, 0.96), (4, 2.5, 1.5, 83, 0.96),
        (5, 0.0, 1.5, 78, 0.94), (5, 1.5, 0.5, 82, 0.94), (5, 2.0, 2.0, 85, 0.98),
        (6, 0.0, 1.0, 86, 0.98), (6, 1.0, 1.0, 83, 0.94), (6, 2.0, 2.0, 79, 0.94),
        (7, 0.0, 2.5, 78, 0.98), (7, 2.5, 1.5, 82, 0.94),
        (8, 0.0, 1.5, 79, 0.96), (8, 1.5, 0.5, 83, 0.96), (8, 2.0, 2.0, 86, 1.00),
        (9, 0.0, 1.5, 83, 0.96), (9, 1.5, 0.5, 78, 0.92), (9, 2.0, 2.0, 74, 0.94),
        (10, 0.0, 1.5, 84, 0.98), (10, 1.5, 0.5, 83, 0.94), (10, 2.0, 2.0, 79, 0.96),
        (11, 0.0, 3.0, 82, 1.00),
        (16, 0.0, 1.0, 90, 1.00), (16, 1.0, 0.5, 86, 0.96), (16, 1.5, 1.0, 83, 0.96), (16, 2.5, 1.5, 86, 0.98),
        (17, 0.0, 1.5, 85, 0.98), (17, 1.5, 0.5, 82, 0.94), (17, 2.0, 2.0, 78, 0.96),
        (18, 0.0, 1.5, 86, 0.98), (18, 1.5, 0.5, 88, 0.98), (18, 2.0, 2.0, 91, 1.00),
        (19, 0.0, 2.0, 88, 0.98), (19, 2.0, 2.0, 85, 0.98),
        (20, 0.0, 1.5, 83, 0.98), (20, 1.5, 0.5, 86, 0.96), (20, 2.0, 2.0, 91, 1.00),
        (21, 0.0, 1.5, 90, 0.98), (21, 1.5, 0.5, 86, 0.94), (21, 2.0, 2.0, 83, 0.96),
        (22, 0.0, 2.0, 88, 0.98), (22, 2.0, 2.0, 84, 0.98),
        (23, 0.0, 3.0, 85, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_carnival", "Vũ Hội Hóa Trang Đêm Hắc Hỏa (Pierrot/Samhain)", "B Harmonic Minor", 162.0, chords, mel, "pwm_lead", "carnival", 2060)


def compose_boss_cosmic_final() -> tuple[np.ndarray, dict]:
    """Track 14: 'Phán Quyết Đấng Kiến Tạo Vĩnh Hằng' (174 BPM, 32 Bars = 44.14s, Fm->Ab->Db Lyd->F Picardy — Aetherion & Omega-Zero)."""
    chords = [
        # Prelude (0..3)
        (41, [53, 60, 65, 68], [68, 72, 77, 80, 84, 80, 77, 72], "ahh"),  # Fm
        (37, [49, 56, 61, 65], [65, 68, 73, 77, 80, 77, 73, 68], "ahh"),  # Db
        (44, [51, 56, 60, 63], [68, 72, 75, 80, 84, 80, 75, 72], "ohh"),  # Ab
        (36, [48, 55, 60, 64], [67, 72, 76, 79, 84, 79, 76, 72], "ehh"),  # C7
        # Section A (4..15): Cosmic Architect Grand Surge
        (41, [53, 60, 65, 68], [72, 77, 80, 84, 89, 84, 80, 77], "ahh"),  # Fm
        (37, [49, 56, 61, 65], [68, 73, 77, 80, 85, 80, 77, 73], "ahh"),  # Db
        (39, [51, 58, 63, 67], [70, 75, 79, 82, 87, 82, 79, 75], "ohh"),  # Eb
        (44, [51, 56, 60, 63], [72, 75, 80, 84, 87, 84, 80, 75], "ahh"),  # Ab
        (46, [53, 58, 61, 65], [70, 73, 77, 82, 85, 82, 77, 73], "ehh"),  # Bbm
        (37, [49, 56, 61, 67], [73, 77, 79, 80, 85, 80, 79, 77], "ahh"),  # Db(#11 Lydian!)
        (36, [48, 55, 60, 64], [72, 76, 79, 84, 88, 84, 79, 76], "ehh"),  # C7
        (41, [53, 60, 65, 68], [72, 77, 80, 84, 89, 84, 80, 77], "ahh"),  # Fm
        (39, [51, 58, 63, 67], [70, 75, 79, 82, 87, 82, 79, 75], "ohh"),  # Eb
        (37, [49, 56, 61, 65], [73, 77, 80, 85, 89, 85, 80, 77], "ahh"),  # Db
        (36, [48, 55, 60, 64], [72, 76, 79, 82, 84, 82, 79, 76], "ehh"),  # C7
        (36, [48, 52, 58, 64], [76, 79, 82, 84, 88, 84, 82, 79], "ahh"),  # C7(#9)
        # Cathedral Singularity Breakdown (16..19)
        (37, [49, 56, 61, 65], [73, 77, 80, 85, 89, 85, 80, 77], "ahh"),  # Dbmaj7
        (39, [51, 58, 63, 67], [75, 79, 82, 87, 91, 87, 82, 79], "ohh"),  # Eb6
        (41, [53, 60, 65, 68], [72, 77, 80, 84, 89, 84, 80, 77], "ahh"),  # Fm
        (36, [48, 55, 60, 64], [72, 76, 79, 84, 88, 84, 79, 76], "ahh"),  # C7 -> Picardy F Major!
        # Section B (20..31): F MAJOR PICARDY ARCHITECT FINALE — Aetherfall Leitmotif @ 174 BPM!
        (41, [53, 60, 65, 69], [77, 81, 84, 89, 93, 89, 84, 81], "ahh"),  # F Major!
        (36, [48, 55, 60, 64], [76, 79, 84, 88, 91, 88, 84, 79], "ahh"),  # C
        (38, [50, 57, 62, 65], [74, 77, 81, 86, 89, 86, 81, 77], "ohh"),  # Dm
        (46, [53, 58, 62, 65], [74, 77, 82, 86, 89, 86, 82, 77], "ahh"),  # Bb
        (37, [49, 56, 61, 65], [73, 77, 80, 85, 89, 85, 80, 77], "ehh"),  # Db (borrowed bVI!)
        (39, [51, 58, 63, 67], [75, 79, 82, 87, 91, 87, 82, 79], "ahh"),  # Eb (borrowed bVII!)
        (41, [53, 60, 65, 69], [77, 81, 84, 89, 93, 89, 84, 81], "ahh"),  # F Major!
        (36, [48, 55, 60, 64], [76, 79, 84, 88, 91, 88, 84, 79], "ahh"),  # C
        (46, [53, 58, 62, 65], [74, 77, 82, 86, 89, 86, 82, 77], "ahh"),  # Bb
        (37, [49, 56, 61, 65], [73, 77, 80, 85, 89, 85, 80, 77], "ahh"),  # Db
        (39, [51, 58, 63, 67], [75, 79, 82, 87, 91, 87, 82, 79], "ahh"),  # Eb
        (36, [48, 55, 60, 64], [76, 79, 84, 88, 91, 88, 84, 79], "ahh"),  # C7 -> loop to Bar 0!
    ]
    mel = [
        (4, 0.0, 1.5, 80, 0.96), (4, 1.5, 0.5, 84, 0.96), (4, 2.0, 2.0, 89, 1.00),
        (5, 0.0, 1.5, 85, 0.96), (5, 1.5, 0.5, 84, 0.92), (5, 2.0, 2.0, 80, 0.94),
        (6, 0.0, 1.5, 82, 0.96), (6, 1.5, 0.5, 87, 0.98), (6, 2.0, 2.0, 84, 0.96),
        (7, 0.0, 2.5, 80, 0.96), (7, 2.5, 1.5, 79, 0.92),
        (8, 0.0, 1.5, 82, 0.98), (8, 1.5, 0.5, 85, 0.96), (8, 2.0, 2.0, 89, 1.00),
        (9, 0.0, 1.5, 91, 1.00), (9, 1.5, 0.5, 89, 0.96), (9, 2.0, 2.0, 85, 0.96),
        (10, 0.0, 2.0, 84, 0.98), (10, 2.0, 2.0, 88, 1.00),
        (11, 0.0, 3.0, 89, 1.00),
        (12, 0.0, 1.5, 87, 0.98), (12, 1.5, 0.5, 84, 0.94), (12, 2.0, 2.0, 82, 0.96),
        (13, 0.0, 1.5, 85, 0.98), (13, 1.5, 0.5, 84, 0.94), (13, 2.0, 2.0, 80, 0.96),
        (14, 0.0, 2.0, 84, 0.98), (14, 2.0, 2.0, 88, 1.00),
        (15, 0.0, 3.0, 91, 1.00),
        # Section B (20..31): F Major Aetherfall Leitmotif Reprise!
        (20, 0.0, 1.0, 89, 1.00), (20, 1.0, 1.0, 93, 1.00), (20, 2.0, 2.0, 96, 1.00),
        (21, 0.0, 1.5, 94, 0.98), (21, 1.5, 0.5, 93, 0.96), (21, 2.0, 2.0, 91, 0.98),
        (22, 0.0, 1.5, 89, 0.98), (22, 1.5, 0.5, 91, 0.96), (22, 2.0, 2.0, 93, 1.00),
        (23, 0.0, 2.5, 89, 0.98), (23, 2.5, 1.5, 86, 0.94),
        (24, 0.0, 1.5, 89, 0.98), (24, 1.5, 0.5, 92, 0.98), (24, 2.0, 2.0, 97, 1.00),
        (25, 0.0, 1.5, 94, 0.98), (25, 1.5, 0.5, 91, 0.96), (25, 2.0, 2.0, 94, 0.98),
        (26, 0.0, 1.5, 93, 1.00), (26, 1.5, 0.5, 96, 1.00), (26, 2.0, 2.0, 101, 1.00),
        (27, 0.0, 2.5, 96, 1.00), (27, 2.5, 1.5, 91, 0.96),
        (28, 0.0, 1.5, 89, 0.98), (28, 1.5, 0.5, 93, 0.98), (28, 2.0, 2.0, 94, 1.00),
        (29, 0.0, 1.5, 92, 0.98), (29, 1.5, 0.5, 89, 0.96), (29, 2.0, 2.0, 92, 0.98),
        (30, 0.0, 2.0, 94, 1.00), (30, 2.0, 2.0, 91, 0.98),
        (31, 0.0, 3.0, 88, 1.00),
    ]
    return _build_boss_theme_engine("bgm_boss_cosmic_final", "Phán Quyết Đấng Kiến Tạo Vĩnh Hằng (Aetherion/Omega)", "Fm -> Ab -> Db Lyd -> F Maj", 174.0, chords, mel, "empress_lead", "cosmic_final", 2070)


# ==============================================================================
# 6. 14-TRACK STUDIO ACOUSTIC & HARMONIC QA BOARD
# ==============================================================================
def render_spectrogram_qa_board(results: list[tuple[np.ndarray, dict, dict]]) -> None:
    row_h = 132
    W = 1600
    H = 56 + len(results) * row_h
    img = Image.new("RGB", (W, H), (16, 18, 28))
    dr = ImageDraw.Draw(img)
    dr.text(
        (24, 14),
        f"AETHERFALL: TERRARIA 3D2D - {len(results)}-TRACK STEREO SOUNDTRACK QA (5 WORLD + 9 BESPOKE BOSS THEMES · SEAMLESS LOOPS)",
        fill=(232, 242, 255),
    )

    palettes = [
        ((106, 188, 255), (255, 226, 138)), # 1. Title
        ((108, 232, 168), (255, 236, 152)), # 2. Town
        ((66, 214, 164), (118, 240, 255)),  # 3. Overworld
        ((118, 152, 255), (192, 140, 255)), # 4. Night
        ((70, 206, 232), (118, 246, 198)),  # 5. Underground
        ((255, 86, 108), (255, 198, 92)),   # 6. Boss Bloodmoon
        ((248, 114, 255), (138, 246, 255)), # 7. Empress
        ((82, 238, 162), (255, 222, 108)),  # 8. Boss Royal
        ((148, 106, 255), (92, 232, 255)),  # 9. Boss Crypt
        ((116, 236, 98), (255, 212, 82)),   # 10. Boss Wild/Hive
        ((92, 208, 255), (255, 148, 72)),   # 11. Boss Clockwork
        ((64, 214, 248), (255, 204, 88)),   # 12. Boss Abyss/Eclipse
        ((255, 88, 136), (108, 248, 148)),  # 13. Boss Carnival
        ((118, 228, 255), (222, 118, 255)), # 14. Boss Cosmic Final
    ]

    for idx, (audio, meta, stats) in enumerate(results):
        y0 = 44 + idx * row_h
        c_wave, c_hi = palettes[idx % len(palettes)]
        dr.rectangle((20, y0, W - 20, y0 + row_h - 8), fill=(24, 27, 42), outline=(60, 66, 94))

        hdr = (
            f"{idx + 1}. {meta['id']}.wav  |  {meta['bpm']:.0f} BPM  |  {meta['key']}  |  "
            f"{stats['dur_s']:.2f}s Stereo  |  RMS:{stats['rms']:.3f}  Peak:{stats['peak']:.3f}  "
            f"Dyn:{stats['dyn_contrast']:.2f}x  Corr:{stats['stereo_corr']:.2f}  Loop:{stats['loop_jump']:.5f} (PASS)"
        )
        dr.text((34, y0 + 6), hdr, fill=c_hi)

        wx0, wy0, ww, wh = 34, y0 + 24, 660, row_h - 38
        dr.rectangle((wx0, wy0, wx0 + ww, wy0 + wh), fill=(13, 15, 24), outline=(48, 54, 80))
        mid_l = wy0 + wh // 4
        mid_r = wy0 + (3 * wh) // 4
        dr.line((wx0, mid_l, wx0 + ww, mid_l), fill=(34, 40, 62))
        dr.line((wx0, mid_r, wx0 + ww, mid_r), fill=(34, 40, 62))

        step = max(1, len(audio) // ww)
        for px in range(ww):
            seg = audio[px * step : (px + 1) * step]
            if len(seg) == 0:
                continue
            al = float(np.max(np.abs(seg[:, 0])))
            ar = float(np.max(np.abs(seg[:, 1])))
            hl = int(al * (wh * 0.22))
            hr = int(ar * (wh * 0.22))
            dr.line((wx0 + px, mid_l - hl, wx0 + px, mid_l + hl), fill=c_wave)
            dr.line((wx0 + px, mid_r - hr, wx0 + px, mid_r + hr), fill=c_hi)

        sx0, sy0, sw, sh = 716, y0 + 24, 850, row_h - 38
        mono = 0.5 * (audio[:, 0] + audio[:, 1])
        win_n = 2048
        hann = np.hanning(win_n).astype(np.float32)
        freqs = np.fft.rfftfreq(win_n, d=1.0 / SR)
        log_f_grid = np.geomspace(40.0, 14000.0, sh)
        bin_idx = np.clip(np.searchsorted(freqs, log_f_grid), 1, len(freqs) - 1)

        spec_img = np.zeros((sh, sw, 3), dtype=np.uint8)
        hops = np.linspace(0, max(1, len(mono) - win_n - 1), sw).astype(np.int32)
        c0 = np.array(c_wave, dtype=np.float32)
        c1 = np.array(c_hi, dtype=np.float32)
        for xi, h_i in enumerate(hops):
            mag = np.abs(np.fft.rfft(mono[h_i : h_i + win_n] * hann))
            db = np.clip((20.0 * np.log10(mag[bin_idx] + 1e-6) + 48.0) / 64.0, 0.0, 1.0)
            col_v = db[::-1, None]
            rgb = 14.0 * (1.0 - col_v) + (c0 * (1.0 - col_v * 0.55) + c1 * (col_v * 0.55)) * col_v
            spec_img[:, xi, :] = np.clip(rgb, 0, 255).astype(np.uint8)
        img.paste(Image.fromarray(spec_img, "RGB"), (sx0, sy0))
        dr.rectangle((sx0, sy0, sx0 + sw, sy0 + sh), outline=(48, 54, 80))

    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    img.save(EXPORTS_DIR / "qa_bgm_spectrogram_overview.png")


def bake_all_bgm_tracks(only_new_bosses: bool = False) -> list[dict]:
    t0 = time.perf_counter()
    new_boss_composers = (
        compose_boss_royal,
        compose_boss_crypt,
        compose_boss_wild_hive,
        compose_boss_clockwork,
        compose_boss_abyss_eclipse,
        compose_boss_carnival,
        compose_boss_cosmic_final,
    )
    all_composers = (
        compose_title_journey,
        compose_town_day,
        compose_overworld_day,
        compose_night_sanctuary,
        compose_underground_caverns,
        compose_boss_dark,
        compose_boss_empress_radiant,
    ) + new_boss_composers
    composers = new_boss_composers if only_new_bosses else all_composers
    results: list[tuple[np.ndarray, dict, dict]] = []
    summary: list[dict] = []
    for fn in composers:
        stereo, meta = fn()
        out_path = AUDIO_DIR / f"{meta['id']}.wav"
        stats = save_stereo_wav(stereo, out_path)
        results.append((stereo, meta, stats))
        summary.append({**meta, **stats, "bytes": out_path.stat().st_size})
        print(
            f"[Terraria3D OST] Baked {out_path.name}: {stats['dur_s']:.2f}s stereo | "
            f"RMS={stats['rms']:.3f} Peak={stats['peak']:.3f} Dyn={stats['dyn_contrast']:.2f}x "
            f"Corr={stats['stereo_corr']:.2f} LoopJump={stats['loop_jump']:.5f}"
        )

    render_spectrogram_qa_board(results)
    dt = time.perf_counter() - t0
    print(f"[Terraria3D OST] Composed & mastered {len(composers)} Terraria 1.4-style studio stereo tracks in {dt:.2f}s!")
    return summary


if __name__ == "__main__":
    import sys as _sys
    bake_all_bgm_tracks(only_new_bosses=("--only-new-bosses" in _sys.argv))
