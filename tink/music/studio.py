"""Pure NumPy/SciPy Carnatic & Sangam nature synthesizer (48 kHz stereo)."""
from functools import lru_cache
from math import pi, sqrt
from pathlib import Path
import wave

import numpy as np
from scipy import signal

from tink.timeline import RATE, SAMPLES

TAU = 2.0 * pi
_TABLE = 8192


def midi_hz(pitch: float) -> float:
    return 440.0 * (2.0 ** ((pitch - 69.0) / 12.0))


def _window(t: np.ndarray, attack: float, release: float) -> np.ndarray:
    a = np.minimum(1.0, np.minimum(t / max(1e-4, attack), (t[-1] - t) / max(1e-4, release)))
    return (0.5 - 0.5 * np.cos(pi * np.maximum(0.0, a))).astype(np.float32)


@lru_cache(maxsize=64)
def _table(kind: str, register: int) -> np.ndarray:
    f = 440.0 * (2.0 ** (register / 2.0))
    arr = np.zeros(_TABLE, dtype=np.float32)
    ph = np.arange(_TABLE, dtype=np.float32) * (TAU / _TABLE)
    for k in range(1, min(60, int(12500 / f)) + 1):
        hz = f * k
        if kind == "nadaswaram":
            # Bright nasal double-reed formant around 1.1 kHz
            level = (0.55 + 1.35 * np.exp(-((hz - 1150.0) / 520.0) ** 2)) * (k ** -0.82)
            level /= 1.0 + (hz / 3400.0) ** 2
        elif kind == "kuzhal":
            # Warm airy bamboo flute dominated by fundamental + soft upper harmonics
            weights = (1.0, 0.36, 0.14, 0.08, 0.035, 0.02, 0.01)
            level = weights[k - 1] if k <= len(weights) else 0.0
        elif kind == "tanpura":
            # Curved javari bridge buzz across rich high partials
            level = (0.72 + 1.2 * np.exp(-((hz - 950.0) / 600.0) ** 2)) * (k ** -0.78)
            level /= 1.0 + (hz / 5200.0) ** 2
        else:
            level = (k ** -1.1) / (1.0 + (hz / 3600.0) ** 2)
        if level:
            arr += np.sin(k * ph + (k ** 1.45) * 0.21) * level
    return arr / (arr.std() + 1e-8)


class Studio:
    def __init__(self, samples: int = SAMPLES, seed: int = 19205):
        self.rng = np.random.default_rng(seed)
        self.mix = np.zeros((samples, 2), dtype=np.float32)
        self.room = np.zeros(samples, dtype=np.float32)

    def _add(self, start: float, y: np.ndarray, gain: float, pan: float = 0.0, send: float = 0.32):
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

    def play(self, note):
        start, kind, duration, pitch, level, pan = note[:6]
        bend = note[6] if len(note) > 6 else 0.0
        n = max(64, round(duration * RATE))
        t = np.arange(n, dtype=np.float32) / RATE
        hz = midi_hz(pitch)

        if kind == "tanpura":
            self._tanpura(start, t, hz, level, pan)
        elif kind == "veena":
            self._veena(start, t, hz, level, pan, bend)
        elif kind in ("kuzhal", "nadaswaram"):
            self._reed(kind, start, t, hz, level, pan, bend)
        elif kind == "bell":
            self._bell(start, t, hz, level, pan)
        elif kind == "mridangam":
            self._mridangam(start, t, hz, level, pan)
        elif kind == "surf":
            self._surf(start, t, level, pan)
        elif kind == "rain":
            self._rain(start, t, level)
        elif kind == "thunder":
            self._thunder(start, t, level, pan)
        elif kind == "wind":
            self._wind_fx(start, t, level, pan)
        elif kind == "peacock":
            self._peacock_call(start, t, hz, level, pan)

    def _tanpura(self, start, t, hz, amp, pan):
        # Gently plucked repeating tanpura shimmer with warm javari harmonic bloom
        env = _window(t, 0.14, 0.95) * (0.62 + 0.38 * np.exp(-0.55 * t))
        tbl = _table("tanpura", round(2 * np.log2(hz / 440.0)))
        idx = np.cumsum(1.0 + 0.0018 * np.sin(TAU * 0.48 * t), dtype=np.float64) * (hz * _TABLE / RATE)
        base = idx.astype(np.int64)
        frac = (idx - base).astype(np.float32)
        wave = (1 - frac) * tbl[base % _TABLE] + frac * tbl[(base + 1) % _TABLE]
        # Subtle slow low-pass sweep mimics jawari thread overtones breathing
        swirl = 0.65 + 0.35 * np.sin(TAU * 0.31 * t)
        self._add(start, wave * env * swirl, amp, pan, send=0.45)

    def _veena(self, start, t, hz, amp, pan, bend=0.0):
        """Plucked Saraswati veena with optional gamaka pitch glide."""
        y = np.zeros_like(t)
        # Smooth gamaka deflection settling into target pitch
        if bend != 0.0:
            ratio_curve = 2.0 ** ((bend * np.exp(-3.4 * t) + 0.04 * np.sin(TAU * 4.8 * t) * np.exp(-1.1 * t)) / 12.0)
        else:
            ratio_curve = 1.0 + 0.004 * np.sin(TAU * 4.6 * t) * (1.0 - np.exp(-5.0 * t))
        ph = np.cumsum(hz * ratio_curve, dtype=np.float64) * (TAU / RATE)
        for k in range(1, 13):
            if k * hz > 14000:
                break
            inharm = sqrt(1.0 + 0.00028 * k * k)
            lvl = (np.sin(0.27 * pi * k) / (k ** 1.08))
            y += (lvl * np.sin(k * ph * inharm) * np.exp(-(1.35 + 0.42 * k) * t)).astype(np.float32)
        # Soft fingernail pluck transient
        y += 0.14 * self._noise(t.size, 1100, 6200) * np.exp(-95.0 * t)
        y *= _window(t, 0.004, 0.12)
        self._add(start, y, amp * 1.4, pan, send=0.52)

    def _reed(self, kind, start, t, hz, amp, pan, bend=0.0):
        flute = kind == "kuzhal"
        env = _window(t, 0.075 if flute else 0.055, 0.24)
        env *= 0.80 + 0.22 * np.sin(pi * t / max(0.01, t[-1]))
        vib = np.sin(TAU * (5.1 if flute else 5.6) * t + self.rng.uniform(0, TAU))
        glide = (bend * np.exp(-5.0 * t)) / 12.0 if bend else (-0.016 if flute else -0.022) * np.exp(-18.0 * t)
        pitch_mod = (2.0 ** glide) * (1.0 + (0.008 if flute else 0.006) * vib * (1.0 - np.exp(-4.0 * t)))
        tbl = _table(kind, round(2 * np.log2(hz / 440.0)))
        idx = np.cumsum(pitch_mod, dtype=np.float64) * (hz * _TABLE / RATE)
        base = idx.astype(np.int64)
        frac = (idx - base).astype(np.float32)
        w = (1 - frac) * tbl[base % _TABLE] + frac * tbl[(base + 1) % _TABLE]
        breath = self._noise(t.size, 900, 5200) * ((0.06 + 0.18 * np.exp(-18 * t)) if flute else 0.018)
        y = (w * (1.0 + 0.05 * vib) + breath) * env
        self._add(start, y, amp, pan, send=0.58)

    def _bell(self, start, t, hz, amp, pan):
        y = np.zeros_like(t)
        for k, (r, lvl, decay) in enumerate((
            (1.0, 1.0, 0.72),
            (2.01, 0.56, 1.05),
            (2.74, 0.38, 1.45),
            (3.92, 0.24, 2.05),
            (5.40, 0.12, 2.75),
        )):
            if r * hz < 15000:
                y += lvl * np.sin(TAU * hz * r * t) * np.exp(-decay * t)
        y *= _window(t, 0.003, 0.18)
        self._add(start, y, amp, pan, send=0.72)

    def _mridangam(self, start, t, hz, amp, pan):
        # Valanthalai pitched head + syahi ring + crisp finger slap
        bend = 1.0 + 0.14 * np.exp(-32.0 * t)
        ph = np.cumsum(hz * bend, dtype=np.float64) * (TAU / RATE)
        body = (np.sin(ph) * np.exp(-6.5 * t) + 0.42 * np.sin(2.0 * ph) * np.exp(-11.0 * t)).astype(np.float32)
        slap = self._noise(t.size, 750, 3800) * np.exp(-52.0 * t) * 0.42
        self._add(start, (body + slap) * _window(t, 0.002, 0.06), amp, pan, send=0.28)

    def _surf(self, start, t, amp, pan):
        # Slow breathing Coromandel ocean waves washing ashore
        sw = (0.35 + 0.65 * (0.5 - 0.5 * np.cos(TAU * t / 4.2))) ** 1.4
        foam = self._noise(t.size, 180, 2600) * sw
        deep = self._noise(t.size, 45, 340) * (0.5 + 0.5 * sw)
        env = _window(t, 0.65, 0.85)
        self._add(start, (foam * 0.6 + deep * 0.7) * env, amp, pan, send=0.35)

    def _rain(self, start, t, amp):
        env = _window(t, 0.7, 0.9)
        hiss_l = self._noise(t.size, 1100, 7200) * env
        hiss_r = self._noise(t.size, 1250, 7500) * env
        patter = self._noise(t.size, 320, 1400) * env * 0.55
        self._add(start, hiss_l + patter, amp, -0.55, send=0.22)
        self._add(start, hiss_r + patter * 0.85, amp, 0.55, send=0.22)

    def _thunder(self, start, t, amp, pan):
        rumble = self._noise(t.size, 32, 185)
        crack = self._noise(t.size, 260, 1600) * np.exp(-5.5 * t) * 0.55
        env = _window(t, 0.025, 0.85) * np.exp(-0.95 * t)
        mod = 0.68 + 0.32 * np.sin(TAU * 2.1 * t)
        self._add(start, (rumble * 1.15 * mod + crack) * env, amp, pan, send=0.68)

    def _wind_fx(self, start, t, amp, pan):
        lfo = 0.45 + 0.55 * (0.5 + 0.5 * np.sin(TAU * 0.34 * t + 0.4))
        gust = self._noise(t.size, 220, 1350) * lfo
        whistle = self._noise(t.size, 620, 1650) * (lfo ** 2) * 0.4
        env = _window(t, 0.8, 0.9)
        self._add(start, (gust + whistle) * env, amp, pan, send=0.45)

    def _peacock_call(self, start, t, hz, amp, pan):
        # Expressive mournful downward slide mimicking the Indian peafowl cry ("may-ao")
        ratio = 2.0 ** (np.interp(t / max(0.01, t[-1]), [0.0, 0.25, 0.72, 1.0], [0.0, 0.35, -0.45, -1.2]) / 12.0)
        ph = np.cumsum(hz * ratio, dtype=np.float64) * (TAU / RATE)
        y = (0.75 * np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.22 * np.sin(3 * ph)).astype(np.float32)
        y *= _window(t, 0.08, 0.22) * (0.65 + 0.35 * np.sin(pi * t / max(0.01, t[-1])))
        self._add(start, y, amp, pan, send=0.72)

    def _reverb(self):
        # Lightweight lush temple/hall early reflections + decaying noise tail
        ir_len = int(RATE * 2.1)
        t = np.arange(ir_len, dtype=np.float32) / RATE
        tail = self.rng.standard_normal(ir_len).astype(np.float32) * np.exp(-2.6 * t)
        sos = signal.butter(2, [180, 4800], btype="bandpass", fs=RATE, output="sos")
        tail = signal.sosfilt(sos, tail).astype(np.float32)
        ir_l = tail.copy()
        ir_r = np.roll(tail, int(0.017 * RATE))
        for delay, g in ((0.023, 0.42), (0.041, 0.34), (0.073, 0.25)):
            idx = int(delay * RATE)
            ir_l[idx] += g
            ir_r[idx + 120] += g * 0.92
        wet_l = signal.fftconvolve(self.room, ir_l, mode="full")[: len(self.mix)]
        wet_r = signal.fftconvolve(self.room, ir_r, mode="full")[: len(self.mix)]
        scale = 0.045
        self.mix[:, 0] += wet_l * scale
        self.mix[:, 1] += wet_r * scale

    def master(self) -> np.ndarray:
        self._reverb()
        # Gentle fade-in / fade-out margins
        fi = int(RATE * 0.4)
        fo = int(RATE * 1.4)
        self.mix[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
        self.mix[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]
        # Soft saturation & headroom normalization (-1.6 dBTP)
        y = np.tanh(self.mix * 1.15)
        peak = float(np.max(np.abs(y)))
        if peak > 1e-6:
            y *= 0.83 / peak
        return y


def write_wav_24bit(path: Path, stereo: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    clipped = np.clip(stereo, -1.0, 1.0)
    ints = np.round(clipped * ((1 << 23) - 1)).astype("<i4")
    raw = ints.view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(3)
        wf.setframerate(RATE)
        wf.writeframes(raw)
