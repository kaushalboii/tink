"""Cinematic 66s synthesized soundtrack for Kanchipuram — One Gold Thread (48 kHz stereo).

Combines crisp wooden pit-loom shuttle clacks (stereo panned left-right in exact sync with K04),
warm bamboo reed beater thuds, taut silk string plucks in a Hamsadhwani/Mohanam pentatonic scale,
shimmering metallic zari chimes as temple borders and lotus medallions bloom, a fluttering silk
wind rush during the unfurling, and a tranquil single-thread harmonic close.
"""
from math import pi, sqrt
from pathlib import Path
import wave

import numpy as np
from scipy import signal

from kanchipuram.timeline import RATE, SAMPLES

TAU = 2.0 * pi


def _midi_hz(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def _env(t: np.ndarray, a: float, r: float) -> np.ndarray:
    u = np.minimum(1.0, np.minimum(t / max(1e-4, a), (t[-1] - t) / max(1e-4, r)))
    return (0.5 - 0.5 * np.cos(pi * np.maximum(0.0, u))).astype(np.float32)


class LoomScore:
    def __init__(self, samples: int = SAMPLES, seed: int = 20260412):
        self.rng = np.random.default_rng(seed)
        self.mix = np.zeros((samples, 2), dtype=np.float32)
        self.hall = np.zeros(samples, dtype=np.float32)

    def _add(self, start: float, y: np.ndarray, gain: float, pan: float = 0.0, send: float = 0.34):
        pan = float(np.clip(pan, -0.95, 0.95))
        k = round(start * RATE)
        a, b = max(0, k), min(len(self.mix), k + len(y))
        if a >= b:
            return
        x = y[a - k : b - k].astype(np.float32) * gain
        self.mix[a:b, 0] += x * sqrt(0.5 * (1.0 - pan))
        self.mix[a:b, 1] += x * sqrt(0.5 * (1.0 + pan))
        self.hall[a:b] += x * send

    def _noise(self, n: int, lo: float, hi: float) -> np.ndarray:
        raw = self.rng.standard_normal(n).astype(np.float32)
        hi = min(hi, RATE * 0.45)
        lo = max(20.0, min(lo, hi - 30.0))
        sos = signal.butter(2, [lo, hi], btype="bandpass", fs=RATE, output="sos")
        y = signal.sosfilt(sos, raw).astype(np.float32)
        return y / (y.std() + 1e-9)

    def wood_clack(self, start: float, pitch: float = 520.0, pan: float = 0.0, gain: float = 0.28):
        """Crisp hardwood shuttle impact (thak-tak)."""
        n = int(0.085 * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        body = (
            np.sin(TAU * pitch * t) * np.exp(-t * 48.0)
            + 0.52 * np.sin(TAU * (pitch * 2.18) * t) * np.exp(-t * 78.0)
            + 0.28 * np.sin(TAU * (pitch * 3.42) * t) * np.exp(-t * 110.0)
        )
        click = self._noise(n, 1400, 4200) * np.exp(-t * 120.0) * 0.48
        self._add(start, body + click, gain, pan=pan, send=0.22)

    def beater_thud(self, start: float, gain: float = 0.26, pan: float = 0.0):
        """Warm wooden bamboo loom reed beater strike."""
        n = int(0.18 * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        f = 132.0 * np.exp(-t * 12.0) + 74.0
        tone = np.sin(TAU * np.cumsum(f) / RATE) * np.exp(-t * 20.0)
        wood = self._noise(n, 260, 1100) * np.exp(-t * 36.0) * 0.35
        self._add(start, tone + wood, gain, pan=pan, send=0.28)

    def shuttle_whoosh(self, start: float, dur: float = 0.72, left_to_right: bool = True, gain: float = 0.14):
        """Silky whisper panning across the stereo field as the shuttle flies."""
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        env = _env(t, 0.14, 0.18)
        tex = self._noise(n, 900, 4400) * env
        steps = 6
        seg = n // steps
        for s in range(steps):
            u = (s + 0.5) / steps
            pan = (-0.75 + 1.5 * u) if left_to_right else (0.75 - 1.5 * u)
            self._add(start + s * (dur / steps), tex[s * seg : (s + 1) * seg], gain, pan=pan, send=0.18)

    def silk_pluck(self, start: float, midi: float, dur: float = 1.9, gain: float = 0.18, pan: float = 0.0):
        """Taut silk string pluck (warm Karplus-like harmonic synthesis)."""
        freq = _midi_hz(midi)
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        y = np.zeros(n, dtype=np.float32)
        for h, amp, damp in (
            (1.0, 1.00, 1.6),
            (2.0, 0.46, 2.7),
            (3.0, 0.24, 4.1),
            (4.0, 0.13, 5.8),
            (5.0, 0.07, 7.6),
        ):
            y += amp * np.sin(TAU * (freq * h) * t + 0.18 * np.sin(TAU * 4.6 * t)) * np.exp(-t * damp)
        attack = 1.0 - np.exp(-t * 280.0)
        pluck_noise = self._noise(n, freq * 1.4, min(7000, freq * 6.0)) * np.exp(-t * 95.0) * 0.22
        self._add(start, (y * attack) + pluck_noise, gain, pan=pan, send=0.45)

    def zari_chime(self, start: float, midi: float, dur: float = 3.2, gain: float = 0.11, pan: float = 0.0):
        """Shimmering metallic gold-thread harmonic bell."""
        freq = _midi_hz(midi)
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        y = (
            1.00 * np.sin(TAU * freq * t) * np.exp(-t * 1.15)
            + 0.48 * np.sin(TAU * (freq * 2.003) * t) * np.exp(-t * 1.9)
            + 0.28 * np.sin(TAU * (freq * 2.756) * t) * np.exp(-t * 2.8)
            + 0.16 * np.sin(TAU * (freq * 4.11) * t) * np.exp(-t * 4.0)
        )
        y *= (1.0 - np.exp(-t * 180.0))
        self._add(start, y, gain, pan=pan, send=0.58)

    def drone_pad(self, start: float, dur: float, midis: tuple[float, ...], gain: float = 0.085):
        """Gentle tanpura-inspired warm silk drone bed."""
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        env = _env(t, min(2.2, dur * 0.22), min(2.6, dur * 0.28))
        y = np.zeros(n, dtype=np.float32)
        for m in midis:
            f = _midi_hz(m)
            vib = 0.0022 * np.sin(TAU * 0.28 * t + m)
            phase = TAU * f * (t + vib)
            y += (0.7 * np.sin(phase) + 0.22 * np.sin(phase * 2.0) + 0.08 * np.sin(phase * 3.0))
        y = (y / max(1, len(midis))) * env
        self._add(start, y, gain, pan=-0.12, send=0.45)
        self._add(start, y * 0.94, gain * 0.85, pan=0.14, send=0.45)

    def silk_wind(self, start: float, dur: float, gain: float = 0.16):
        """Airy fluttering cloth rush as the finished saree unfurls."""
        n = int(dur * RATE)
        t = np.arange(n, dtype=np.float32) / RATE
        env = _env(t, 1.1, 1.4)
        mod = 0.65 + 0.35 * np.sin(TAU * 1.4 * t)
        y = (self._noise(n, 420, 2600) * 0.72 + self._noise(n, 2400, 6200) * 0.28) * env * mod
        self._add(start, y, gain, pan=0.0, send=0.42)

    def master(self) -> np.ndarray:
        """Apply silky stereo hall reverb tail and gentle -1 dBFS normalization."""
        ir_len = int(1.65 * RATE)
        t = np.arange(ir_len, dtype=np.float32) / RATE
        ir_l = self.rng.standard_normal(ir_len).astype(np.float32) * np.exp(-t * 2.9)
        ir_r = self.rng.standard_normal(ir_len).astype(np.float32) * np.exp(-t * 2.7)
        for ir in (ir_l, ir_r):
            sos = signal.butter(2, 4200, btype="lowpass", fs=RATE, output="sos")
            ir[:] = signal.sosfilt(sos, ir)
            ir /= (np.linalg.norm(ir) + 1e-9)
        rev_l = signal.fftconvolve(self.hall, ir_l, mode="full")[: len(self.mix)]
        rev_r = signal.fftconvolve(self.hall, ir_r, mode="full")[: len(self.mix)]
        out = self.mix.copy()
        out[:, 0] += rev_l * 0.42
        out[:, 1] += rev_r * 0.42
        # Soft gentle limiter + tiny fade-in/out
        out = np.tanh(out * 1.12)
        fade_in = int(0.35 * RATE)
        fade_out = int(1.1 * RATE)
        out[:fade_in] *= np.linspace(0.0, 1.0, fade_in)[:, None]
        out[-fade_out:] *= np.linspace(1.0, 0.0, fade_out)[:, None]
        peak = float(np.max(np.abs(out))) + 1e-9
        return (out / peak * 0.89).astype(np.float32)


def compose(out_wav: Path) -> None:
    s = LoomScore()
    # Warm Mohanam / Hamsadhwani pentatonic pitch palette rooted on D (D–E–F#–A–B)
    D3, A3, D4, E4, Fs4, A4, B4, D5, E5, Fs5, A5 = 50, 57, 62, 64, 66, 69, 71, 74, 76, 78, 81

    # Continuous delicate tanpura silk drone bed
    s.drone_pad(0.2, 65.4, (D3, A3, D4), gain=0.075)

    # K01 (0–6s): The Cocoon — fragile opening plucks as one gold thread unspools
    s.zari_chime(0.8, A5, dur=4.2, gain=0.09, pan=-0.25)
    for t, m, p in ((1.6, D5, -0.15), (2.7, E5, 0.12), (3.8, Fs5, 0.25), (4.9, A5, 0.0)):
        s.silk_pluck(t, m, dur=2.2, gain=0.14, pan=p)

    # K02 (6–13s): The Calligraphy Line — soaring melodic sweep
    for t, m, p in (
        (6.4, D4, -0.4), (7.3, Fs4, -0.2), (8.2, A4, 0.0), (9.1, B4, 0.2),
        (10.0, D5, 0.35), (10.9, E5, 0.1), (11.8, Fs5, -0.15),
    ):
        s.silk_pluck(t, m, dur=2.1, gain=0.16, pan=p)
    s.zari_chime(8.4, D5, dur=3.4, gain=0.10, pan=0.28)
    s.zari_chime(11.4, A5, dur=3.2, gain=0.10, pan=-0.22)

    # K03 (13–20s): Warping the Silk — crisp descending warp rain strings
    warp_scale = (D4, E4, Fs4, A4, B4, D5, E5, Fs5, A5)
    for i in range(18):
        tt = 13.2 + i * 0.34
        m = warp_scale[i % len(warp_scale)]
        pan = -0.7 + (i / 17.0) * 1.4
        s.silk_pluck(tt, m, dur=1.4, gain=0.10, pan=pan)
    s.beater_thud(18.8, gain=0.20)

    # K04 (20–28s): The Flying Shuttle — EXACT 1.0s shuttle throws matching visual frames!
    for p_idx in range(8):
        t0 = 20.0 + p_idx * 1.0
        ltr = (p_idx % 2 == 0)
        s.wood_clack(t0 + 0.04, pitch=560 if ltr else 490, pan=-0.78 if ltr else 0.78, gain=0.28)
        s.shuttle_whoosh(t0 + 0.08, dur=0.72, left_to_right=ltr, gain=0.15)
        s.wood_clack(t0 + 0.84, pitch=480 if ltr else 545, pan=0.78 if ltr else -0.78, gain=0.28)
        s.beater_thud(t0 + 0.90, gain=0.24)
        s.silk_pluck(t0 + 0.44, (D4, Fs4, A4, D5)[p_idx % 4], dur=1.1, gain=0.12, pan=0.0)

    # K05 (28–36s): Korvai — interlocking braided rhythm + molten gold peak
    for k in range(10):
        tk = 28.4 + k * 0.68
        s.wood_clack(tk, pitch=620 if k % 2 == 0 else 470, pan=-0.35 if k % 2 == 0 else 0.35, gain=0.22)
        s.silk_pluck(tk + 0.05, (E4, A4, B4, D5, Fs5)[k % 5], dur=1.35, gain=0.14, pan=0.25 if k % 2 == 0 else -0.25)
    # Sacred gold interlock ignition at t=32.2s
    s.zari_chime(32.2, D5, dur=3.8, gain=0.13, pan=0.0)
    s.zari_chime(32.35, A5, dur=3.6, gain=0.11, pan=-0.2)
    s.zari_chime(32.5, Fs5, dur=3.4, gain=0.10, pan=0.2)

    # K06 (36–44s): Temple Border & Gopuram — regal temple bells rising with the spire
    for i, m in enumerate((D4, Fs4, A4, D5, Fs5, A5)):
        s.zari_chime(36.6 + i * 1.15, m, dur=3.8, gain=0.11, pan=-0.45 + i * 0.18)
    s.beater_thud(38.0, gain=0.20)
    s.beater_thud(41.2, gain=0.22)

    # K07 (44–51s): Lotus & Vine Buttis — delicate sparkling pentatonic arpeggio
    arp = (D5, E5, Fs5, A5, Fs5, E5, D5, B4, A4, D5, Fs5, A5)
    for i, m in enumerate(arp):
        s.silk_pluck(44.3 + i * 0.52, m, dur=1.9, gain=0.14, pan=-0.5 + (i % 5) * 0.25)
    s.zari_chime(45.5, D5, dur=3.6, gain=0.10, pan=0.0)
    s.zari_chime(48.2, Fs5, dur=3.4, gain=0.10, pan=0.3)

    # K08 (51–57s): The Loom's Rhythm — kinetic metronomic bobbins & string pulse
    for i in range(12):
        ti = 51.2 + i * 0.46
        s.wood_clack(ti, pitch=580 if i % 2 == 0 else 440, pan=-0.42 if i % 2 == 0 else 0.42, gain=0.21)
        if i % 2 == 0:
            s.beater_thud(ti + 0.02, gain=0.19)
            s.silk_pluck(ti, (D4, A4, D5)[(i // 2) % 3], dur=0.95, gain=0.13, pan=0.0)

    # K09 (57–62s): Unfurling in the Wind — fluttering silk breeze & wide golden chord
    s.silk_wind(56.8, 5.4, gain=0.17)
    for m, p in ((D4, -0.5), (A4, -0.2), (D5, 0.0), (Fs5, 0.25), (A5, 0.5)):
        s.zari_chime(57.6, m, dur=4.5, gain=0.095, pan=p)

    # K10 (62–66s): Finale — one quiet woodblock seal tap & fading gold harmonic
    s.zari_chime(62.2, D5, dur=3.6, gain=0.12, pan=0.0)
    s.silk_pluck(62.4, A4, dur=3.1, gain=0.12, pan=0.0)
    s.wood_clack(63.4, pitch=510, pan=0.32, gain=0.18)

    pcm = s.master()
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    pcm16 = np.clip(pcm * 32767.0, -32768, 32767).astype("<i2")
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(RATE)
        wf.writeframes(pcm16.tobytes())
