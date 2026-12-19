"""Cinematic 66s synthesized soundtrack for Dhanushkodi 1964 (48 kHz stereo).

Combines steam-train chugs, telegraph clicks, echoing minor-third train whistle,
coastal surf, cyclone gale, lightning-locked thunder rolls, tidal wave crash,
sudden hush, lonely coastal bamboo flute (kuzhal), and closing bronze church bell.
"""
from math import pi, sqrt
from pathlib import Path
import wave

import numpy as np
from scipy import signal

from dhanushkodi.timeline import RATE, SAMPLES

TAU = 2.0 * pi


def _midi_hz(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def _env(t: np.ndarray, a: float, r: float) -> np.ndarray:
    u = np.minimum(1.0, np.minimum(t / max(1e-4, a), (t[-1] - t) / max(1e-4, r)))
    return (0.5 - 0.5 * np.cos(pi * np.maximum(0.0, u))).astype(np.float32)


class Soundscape:
    def __init__(self, samples: int = SAMPLES, seed: int = 19641222):
        self.rng = np.random.default_rng(seed)
        self.mix = np.zeros((samples, 2), dtype=np.float32)
        self.room = np.zeros(samples, dtype=np.float32)

    def _add(self, start: float, y: np.ndarray, gain: float, pan: float = 0.0, send: float = 0.35):
        pan = float(np.clip(pan, -0.95, 0.95))
        k = round(start * RATE)
        a, b = max(0, k), min(len(self.mix), k + len(y))
        if a >= b:
            return
        x = y[a - k : b - k].astype(np.float32) * gain
        self.mix[a:b, 0] += x * sqrt(0.5 * (1.0 - pan))
        self.mix[a:b, 1] += x * sqrt(0.5 * (1.0 + pan))
        self.room[a:b] += x * send

    def _noise(self, n: int, lo: float, hi: float) -> np.ndarray:
        raw = self.rng.standard_normal(n).astype(np.float32)
        hi = min(hi, RATE * 0.45)
        lo = max(20.0, min(lo, hi - 30.0))
        sos = signal.butter(2, [lo, hi], btype="bandpass", fs=RATE, output="sos")
        y = signal.sosfilt(sos, raw).astype(np.float32)
        return y / (y.std() + 1e-9)

    def telegraph(self, start: float, gain: float = 0.14):
        n = int(0.06 * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        click = self._noise(n, 1800, 5200) * np.exp(-95 * t)
        tone = np.sin(TAU * 920 * t) * np.exp(-42 * t) * 0.45
        self._add(start, click + tone, gain, 0.18, send=0.25)

    def drone(self, start: float, dur: float, midi: float, gain: float, pan: float = 0.0):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        hz = _midi_hz(midi)
        y = (
            np.sin(TAU * hz * t)
            + 0.45 * np.sin(TAU * hz * 2 * t + 0.3)
            + 0.18 * np.sin(TAU * hz * 3 * t + 0.8)
        ).astype(np.float32)
        y *= (0.72 + 0.28 * np.sin(TAU * 0.24 * t)) * _env(t, 0.8, 1.2)
        self._add(start, y, gain, pan, send=0.58)

    def surf(self, start: float, dur: float, gain: float, pan: float = 0.0, period: float = 4.6):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        sw = (0.3 + 0.7 * (0.5 - 0.5 * np.cos(TAU * t / period))) ** 1.4
        foam = self._noise(n, 220, 2600) * sw
        low = self._noise(n, 42, 260) * (0.5 + 0.5 * sw)
        self._add(start, (foam * 0.58 + low * 0.72) * _env(t, 0.9, 1.1), gain, pan, send=0.4)

    def chug_sequence(self, start: float, end: float, bpm_beats: float, gain: float, pan_start: float = -0.5, pan_end: float = 0.5):
        step = 60.0 / bpm_beats
        t_cur = start
        idx = 0
        while t_cur < end:
            u = (t_cur - start) / max(0.1, end - start)
            pan = pan_start + (pan_end - pan_start) * u
            accent = 1.0 if idx % 4 == 0 else (0.75 if idx % 2 == 0 else 0.55)
            n = int(0.17 * RATE)
            t = np.arange(n, dtype=np.float32) / RATE
            steam = self._noise(n, 160, 1450) * np.exp(-22 * t)
            clack = self._noise(n, 60, 280) * np.exp(-38 * t) * 0.7
            self._add(t_cur, (steam + clack) * accent, gain, pan, send=0.28)
            t_cur += step
            idx += 1

    def whistle(self, start: float, dur: float, gain: float, pan: float = 0.12):
        """Warm haunting minor-third Indian steam locomotive whistle echoing over water."""
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        vib = 1.0 + 0.005 * np.sin(TAU * 4.5 * t)
        h1, h2 = _midi_hz(62), _midi_hz(65)  # D4 + F4 mournful coastal minor third
        p1 = np.cumsum(h1 * vib, dtype=np.float64) * (TAU / RATE)
        p2 = np.cumsum(h2 * vib, dtype=np.float64) * (TAU / RATE)
        chord = (
            np.sin(p1) + 0.35 * np.sin(2 * p1)
            + 0.78 * np.sin(p2) + 0.25 * np.sin(2 * p2)
        ).astype(np.float32)
        hiss = self._noise(n, 1000, 3800) * 0.16
        self._add(start, (chord + hiss) * _env(t, 0.22, 0.55), gain, pan, send=0.82)

    def flute(self, start: float, dur: float, midi: float, gain: float, pan: float = 0.0):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        hz = _midi_hz(midi)
        vib = 1.0 + 0.008 * np.sin(TAU * 4.9 * t) * (1.0 - np.exp(-4.0 * t))
        bend = 1.0 - 0.015 * np.exp(-16.0 * t)
        ph = np.cumsum(hz * vib * bend, dtype=np.float64) * (TAU / RATE)
        body = (np.sin(ph) + 0.32 * np.sin(2 * ph) + 0.11 * np.sin(3 * ph)).astype(np.float32)
        breath = self._noise(n, 1100, 4800) * (0.06 + 0.18 * np.exp(-18 * t))
        self._add(start, (body + breath) * _env(t, 0.11, 0.35), gain, pan, send=0.68)

    def wind(self, start: float, dur: float, gain: float, lo=160, hi=1450, pan=0.0):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        lfo = 0.48 + 0.52 * (0.5 + 0.5 * np.sin(TAU * 0.28 * t + 0.3))
        gust = self._noise(n, lo, hi) * lfo
        howl = self._noise(n, 520, 1280) * (lfo ** 2) * 0.42
        self._add(start, (gust + howl) * _env(t, 0.9, 1.0), gain, pan, send=0.45)

    def rain(self, start: float, dur: float, gain: float):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        env = _env(t, 0.8, 0.9)
        self._add(start, self._noise(n, 1150, 7400) * env, gain, -0.52, send=0.2)
        self._add(start, self._noise(n, 1280, 7600) * env, gain, 0.52, send=0.2)
        self._add(start, self._noise(n, 320, 1300) * env * 0.5, gain, 0.0, send=0.25)

    def thunder(self, start: float, dur: float, gain: float, pan: float = 0.0):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        rumble = self._noise(n, 30, 175) * (0.7 + 0.3 * np.sin(TAU * 1.9 * t))
        crack = self._noise(n, 280, 1800) * np.exp(-5.0 * t) * 0.62
        env = _env(t, 0.02, 0.95) * np.exp(-0.82 * t)
        self._add(start, (rumble * 1.25 + crack) * env, gain, pan, send=0.72)

    def wave_crash(self, start: float, dur: float, gain: float):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        deep = self._noise(n, 35, 240)
        roar = self._noise(n, 260, 3200)
        env = _env(t, 0.35, 1.35) * (0.55 + 0.45 * np.exp(-0.6 * np.maximum(0.0, t - 2.6)))
        self._add(start, (deep * 1.15 + roar * 0.85) * env, gain, -0.18, send=0.65)
        self._add(start + 0.14, (deep * 1.05 + roar * 0.8) * env, gain * 0.88, 0.22, send=0.65)

    def bell(self, start: float, dur: float, midi: float, gain: float):
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        hz = _midi_hz(midi)
        y = np.zeros_like(t)
        for r, lvl, dec in ((1.0, 1.0, 0.65), (2.0, 0.52, 0.98), (2.76, 0.34, 1.4), (3.94, 0.2, 2.0)):
            y += lvl * np.sin(TAU * hz * r * t) * np.exp(-dec * t)
        self._add(start, y * _env(t, 0.004, 0.25), gain, 0.0, send=0.82)

    def master(self) -> np.ndarray:
        ir_len = int(RATE * 2.2)
        t = np.arange(ir_len, dtype=np.float32) / RATE
        tail = self.rng.standard_normal(ir_len).astype(np.float32) * np.exp(-2.4 * t)
        sos = signal.butter(2, [160, 4400], btype="bandpass", fs=RATE, output="sos")
        tail = signal.sosfilt(sos, tail).astype(np.float32)
        ir_l = tail.copy()
        ir_r = np.roll(tail, int(0.019 * RATE))
        for d, g in ((0.025, 0.4), (0.047, 0.32), (0.081, 0.24)):
            idx = int(d * RATE)
            ir_l[idx] += g
            ir_r[idx + 110] += g * 0.9
        wet_l = signal.fftconvolve(self.room, ir_l, mode="full")[: len(self.mix)]
        wet_r = signal.fftconvolve(self.room, ir_r, mode="full")[: len(self.mix)]
        self.mix[:, 0] += wet_l * 0.048
        self.mix[:, 1] += wet_r * 0.048

        fi, fo = int(RATE * 0.4), int(RATE * 1.6)
        self.mix[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
        self.mix[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]

        y = np.tanh(self.mix * 1.18)
        peak = float(np.max(np.abs(y)))
        if peak > 1e-6:
            y *= 0.84 / peak
        return y


def build_soundtrack(out_wav: Path) -> Path:
    s = Soundscape()

    # D01 (0–6s): Archival sea chart, telegraph ticks & soft low D drone
    s.drone(0.0, 14.0, 38, 0.14, -0.15)
    s.drone(0.6, 13.4, 45, 0.09, 0.2)
    for ts in (0.9, 1.06, 1.24, 1.52, 1.68, 2.04, 2.2, 2.55, 2.71):
        s.telegraph(ts, 0.11)
    s.surf(0.0, 6.8, 0.10, -0.3)

    # D02 (6–13s): Evening coastal town — warm surf & plaintive flute
    s.surf(5.6, 8.2, 0.15, -0.35)
    s.surf(6.0, 7.8, 0.12, 0.35)
    for st, dur, m in ((6.8, 1.9, 69), (8.6, 1.7, 67), (10.2, 2.1, 65), (12.0, 1.5, 62)):
        s.flute(st, dur, m, 0.16, 0.14)

    # D03 (13–21s): Pamban Bridge crossing — steam chug & distant whistle!
    s.surf(13.0, 8.6, 0.14, 0.0)
    s.chug_sequence(13.2, 21.2, 195.0, 0.18, pan_start=-0.58, pan_end=0.58)
    s.whistle(15.6, 2.4, 0.16, -0.18)
    s.drone(13.0, 16.0, 38, 0.15, 0.0)

    # D04 (21–28s): Inside Carriage No. 3 — muffled rail rhythm, soft rain & warm lament
    s.chug_sequence(21.0, 28.4, 215.0, 0.13, pan_start=-0.1, pan_end=0.1)
    s.rain(21.4, 7.2, 0.09)
    for st, dur, m in ((22.2, 1.8, 62), (24.0, 1.9, 65), (25.8, 2.2, 64)):
        s.flute(st, dur, m, 0.13, -0.12)

    # D05 (28–35s): Barometer falls — rising cyclone wind & heavier rain
    s.wind(27.8, 8.2, 0.22, 160, 1450, -0.25)
    s.rain(28.0, 8.0, 0.16)
    s.drone(28.0, 15.0, 34, 0.16, 0.0)  # ominous Bb1 pedal
    s.bell(31.2, 3.8, 50, 0.12)         # stark low semaphore warning toll

    # D06 (35–43s): Eye of the cyclone — roaring storm + lightning-locked thunder!
    # Lightning 1 at local=94 -> frame 1144 = 38.13s; Lightning 2 at local=178 -> 40.93s
    s.wind(34.8, 9.0, 0.30, 120, 1850, 0.15)
    s.rain(34.8, 9.0, 0.24)
    s.thunder(38.10, 4.2, 0.42, 0.34)
    s.thunder(40.90, 3.8, 0.38, -0.32)
    s.whistle(36.2, 2.6, 0.14, 0.1)     # desperate distant whistle lost in the gale

    # D07 (43–50s): Colossal tidal wave crash swallowing everything
    s.wind(42.8, 6.2, 0.25, 110, 1600, 0.0)
    s.wave_crash(43.2, 6.8, 0.46)
    s.thunder(45.5, 4.2, 0.34, 0.0)

    # D08 (50–56s): Instant hush — gentle deep stillness & quiet fading bell
    s.drone(50.2, 11.0, 38, 0.08, 0.0)
    s.surf(50.8, 6.0, 0.08, 0.0, period=5.8)
    s.bell(51.4, 4.8, 62, 0.12)

    # D09 (56–62s): Ghost town at dawn — calm shore surf & mournful coastal flute
    s.surf(55.6, 10.2, 0.16, -0.3, period=5.4)
    s.surf(56.0, 9.8, 0.13, 0.3, period=5.6)
    for st, dur, m in ((56.8, 1.8, 69), (58.6, 1.7, 65), (60.2, 2.4, 62)):
        s.flute(st, dur, m, 0.16, 0.08)

    # D10 (62–66s): Closing memorial bell fading gracefully into silence
    s.bell(62.2, 4.2, 62, 0.20)
    s.bell(62.5, 3.8, 74, 0.09)

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    stereo = np.clip(s.master(), -1.0, 1.0)
    ints = np.round(stereo * ((1 << 23) - 1)).astype("<i4")
    raw = ints.view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(3)
        wf.setframerate(RATE)
        wf.writeframes(raw)
    return out_wav
