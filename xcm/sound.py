"""Deterministic, sample-free stereo scoring.

The score uses eighth-note offsets/durations, MIDI note numbers and linear
velocities. Picture cues use seconds. No media files enter the synthesizer.
"""
import json
from pathlib import Path
import wave

import numpy as np
from scipy import signal

from .timeline import FPS, LENGTH, OUTPUT

RATE = 48_000
TAU = 2 * np.pi


def _time(length):
    return np.arange(round(RATE * length), dtype=np.float64) / RATE


def _window(t, attack, release):
    """Cosine fades meeting silently at event boundaries."""
    x = np.minimum(t / attack, (t[-1] - t) / release)
    return .5 - .5 * np.cos(np.pi * np.minimum(1, x))


def _band(x, lo, hi):
    sos = signal.butter(2, (lo, hi), fs=RATE, btype="bandpass", output="sos")
    return signal.sosfilt(sos, x)


def _phase(hz):
    return np.cumsum(hz) * (TAU / RATE)


class _Studio:
    """Accumulate one instrument at a time. Keep the delay and hall sends mono."""

    def __init__(self, score, samples):
        self.music = np.zeros((samples, 2), np.float32)
        self.send = np.zeros(samples, np.float32)
        self.rng = np.random.default_rng(score.get("seed", 0))
        self.unit = 30 / score["bpm"]
        self.origin = score.get("offset", 0)
        self.tuning = score.get("a4", 440)

    def at(self, tick):
        return self.origin + self.unit * tick

    def hz(self, pitch):
        return self.tuning * 2 ** ((pitch - 69) / 12)

    def noise(self, t, lo, hi):
        noise = _band(self.rng.standard_normal(t.size), lo, hi)
        return noise / (noise.std() + 1e-8)

    def add(self, start, y, gain=1., pan=0., send=0.):
        first = round(start * RATE)
        a = max(0, first)
        b = min(len(self.music), first + len(y))
        if b <= a:
            return
        src = y[a - first:b - first] * gain
        self.music[a:b, 0] += src * np.sqrt(1 - pan)
        self.music[a:b, 1] += src * np.sqrt(1 + pan)
        self.send[a:b] += src * send

    def flute(self, tick, duration, pitch, velocity, bend):
        """Breathed attack, finger slide in semitones and delayed vibrato."""
        start = self.at(tick)
        t = _time(duration * self.unit + .073)
        freq = self.hz(pitch)
        flutter = self.noise(t, 5, 17)
        vib = np.sin(TAU * self.rng.uniform(5.2, 5.8) * t + .2 * np.sin(14 * t))
        pressure = _window(t, .043, .119) * (1 + .038 * flutter + .059 * vib)
        pressure *= .76 + .24 * np.exp(-16 * t) + .21 * np.sin(np.pi * t / t[-1])
        cents = 93 * bend * np.exp(-30 * t) + 2.4 * flutter
        cents += 17 * vib * (1 - np.exp(-5 * t)) - 27 * np.exp(20 * (t - t[-1]))
        phase = _phase(freq * np.exp2(cents / 1200))
        air = self.noise(t, 1400, 7300)
        jet = self.noise(t, freq * 3.72, freq * 4.24)
        pipe = np.sin(2 * phase + .034 * jet)
        pipe += .147 * pressure * np.sin(4 * phase + .7)
        pipe += .061 * pressure**2 * np.sin(6 * phase) + .02 * np.sin(8 * phase)
        voice = pressure * (pipe + .112 * jet + .039 * air)
        voice += (.39 * air + .44 * jet) * np.exp(-27 * t) * _window(t, .009, .02)
        self.add(start, voice, .146 * velocity, -.05, .49)
        # Two distant echoes with independent drift. Avoid a static chorus.
        for pan in (-.63, .63):
            ph = phase + pan * 9 * t + .3 * np.sin(27 * t + pan)
            echo = .57 * np.sin(ph) + .93 * np.sin(2 * ph) + .14 * np.sin(4 * ph)
            self.add(start + .054 + pan * .027, echo * pressure, .028 * velocity, pan, .37)

    def strings(self, tick, duration, pitches, velocity):
        """Divided bow sections with independent drift and a rising bow."""
        t = _time(duration * self.unit + .28)
        env = _window(t, min(.19, duration * self.unit * .4), .33)
        env *= .7 + .3 * t / t[-1]
        for j, pitch in enumerate(pitches):
            freq = self.hz(pitch)
            for side in (-1, 1):
                pan = side * self.rng.uniform(.44, .86)
                wobble = np.sin(TAU * self.rng.uniform(4.6, 5.5) * t + j + pan)
                ph = _phase(freq * (1 + side * .004 + .005 * wobble +
                                    .0017 * self.noise(t, .7, 4)))
                ph += self.rng.uniform(0, TAU)
                voice = np.zeros_like(t)
                for h in range(1, 14):
                    resonance = 1 + .72 * np.exp(-((h * freq - 2300) / 640)**2)
                    voice += np.sin(h * ph + h * .77) * resonance / h**1.09
                voice += .036 * self.noise(t, 750, 4700)
                self.add(self.at(tick) + j * .009, env * voice, velocity * .035, pan, .22)

    def zither(self, tick, pitch, velocity, pan):
        """Lightly inharmonic string modes, with progressively shorter tails."""
        t = _time(1.36)
        freq = self.hz(pitch)
        ph = _phase(freq * (1 + .01 * np.exp(-26 * t)))
        y = np.zeros_like(t)
        for h in range(1, min(20, int(18_000 / freq))):
            stretch = np.sqrt(1 + .00018 * h * h)
            weight = np.sin(.23 * np.pi * h) / h**1.13
            y += weight * np.sin(ph * h * stretch) * np.exp(-(3 + .56 * h) * t)
        y += .09 * np.exp(-140 * t) * self.noise(t, 1600, 7200)
        self.add(self.at(tick), y * _window(t, .002, .09), .209 * velocity, pan, .32)

    def bass(self, tick, pitch, velocity):
        t = _time(self.unit * 1.08)
        ph = _phase(self.hz(pitch) * (1 + .05 * np.exp(-62 * t)))
        y = np.sin(ph) + .74 * np.sin(2 * ph + .15) + .22 * np.sin(4 * ph)
        y += .11 * np.sin(5 * ph) + .085 * np.sin(6 * ph) + .38 * np.sin(ph * 1.5)
        env = _window(t, .011, .067) * (.62 + .38 * np.exp(-7 * t))
        self.add(self.at(tick), env * np.tanh(.95 * y), .35 * velocity)
        self.add(self.at(tick) + .013, env * np.sin(ph * 1.993), .093 * velocity, .88)
        self.add(self.at(tick) + .021, env * np.sin(ph * 2.008), .09 * velocity, -.89)

    def kick(self, tick, velocity):
        t = _time(.39)
        hz = 40.7 + 8 * np.exp(-10 * t) + 70 * np.exp(-35 * t) + 145 * np.exp(-250 * t)
        ph = _phase(hz)
        amp = np.interp(t, [0, .015, .04, .086, .12, .15, .23, .295, .39],
                        [.6, .85, .94, 1, .47, .99, .95, .63, 0])
        y = np.sin(ph) + .19 * np.sin(2 * ph) * np.exp(-10 * t)
        y += .57 * np.exp(-260 * t) * self.noise(t, 1300, 5700)
        self.add(self.at(tick), .69 * np.tanh(1.24 * y) * amp * _window(t, .001, .065),
                 velocity)

    def clap(self, tick, velocity):
        t = _time(.31)
        ph = _phase(181 + 117 * np.exp(-54 * t))
        y = np.sin(ph) * np.exp(-28 * t) + .5 * np.sin(1.72 * ph) * np.exp(-53 * t)
        self.add(self.at(tick), y * _window(t, .002, .02), .22 * velocity, 0, .13)
        for side in (-1, 1):
            env = .43 * np.exp(-16 * t)
            for dt in (.006, .014, .026):
                env += .38 * np.exp(-((t - dt) / .0037)**2)
            tone = self.noise(t, 950, 1800) + 1.6 * self.noise(t, 2900, 11200)
            self.add(self.at(tick) + .003 * side, tone * env * _window(t, .001, .03),
                     .139 * velocity, side * .61, .27)

    def hat(self, tick, velocity, opened):
        t = _time(.34 if opened else .104)
        env = np.exp((-10 if opened else -40) * t) * _window(t, .001, .021)
        y = self.noise(t, 6600, 15_000) + .67 * self.noise(t, 4100, 6700)
        self.add(self.at(tick), env * y, .097 * velocity, .49 if opened else -.34, .13)

    def effect(self, kind, start, length, level, pan):
        """Picture-synchronous wind, pitched impacts and sparks. Times are seconds."""
        t = _time(length)
        u = t / length
        edge = _window(t, .005, min(.11, length * .2))
        if kind == "impact":
            ph = _phase(38 + 66 * np.exp(-12 * u) + 98 * np.exp(-90 * u))
            y = np.sin(ph) + .3 * np.sin(1.93 * ph) + .53 * self.noise(t, 40, 210)
            y += .27 * np.exp(-16 * u) * self.noise(t, 450, 5200)
            self.add(start, y * edge * np.exp(-4.5 * u), level, pan, .2)
        elif kind == "fall":
            ph = _phase(27 + 40 * np.exp(-3.8 * u))
            self.add(start, (np.sin(ph) + .22 * np.sin(2 * ph)) * _window(t, .2, .47),
                     level, pan)
        elif kind == "spark":
            y = np.zeros_like(t)
            for j, ratio in enumerate((1., 1.52, 2.04, 2.38, 3.96)):
                y += np.sin(TAU * 1305 * ratio * t) * np.exp(-(3 + j) * u) / (j + 1)
            self.add(start, y * edge, level, pan, .48)
        elif kind == "rush":
            for side in (-1, 1):
                swell = np.exp(-((u - .57 - .033 * side) / .24)**2)
                low = self.noise(t, 90, 620)
                high = self.noise(t, 2100, 12500)
                y = .48 * low + (.12 + .23 * swell) * high + .23 * self.noise(t, 790, 2800)
                self.add(start, edge * y * swell, level, pan + .42 * side, .23)
        elif kind == "cymbal":
            for side in (-1, 1):
                y = self.noise(t, 4500, 13400) + .43 * self.noise(t, 2300, 3900)
                y *= np.exp(-4.3 * u) * (1 + .09 * np.sin(121 * t))
                self.add(start, y * edge, level, pan + .73 * side, .26)
        else:
            raise ValueError(f"Unknown picture cue: {kind}")

    def hall(self):
        """Independent band-limited impulse responses with decorrelated reflections."""
        t = _time(2.05)
        for side in (0, 1):
            ir = self.noise(t, 210, 3600) * np.exp(-3.76 * t) * _window(t, .079, .15)
            ir *= .64 / np.linalg.norm(ir)
            for dt, weight in ((.027, .21), (.073, -.28), (.116, .16),
                               (1.5 * self.unit, .46), (3 * self.unit, .18)):
                index = round(RATE * (dt + .013 * side))
                if index < len(ir):
                    ir[index] += weight
            tail = signal.oaconvolve(self.send, ir.astype(np.float32))
            self.music[:, side] += tail[:len(self.music)]

    def finish(self):
        """Linked stereo peak control with lookahead, leaving headroom for AAC."""
        y = self.music
        ramp = min(round(.032 * RATE), len(y) // 2)
        y[:ramp] *= np.linspace(0, 1, ramp, dtype=np.float32)[:, None]
        y[-ramp:] *= np.linspace(1, 0, ramp, dtype=np.float32)[:, None]
        # Measure in short blocks and interpolate the gain, preserving low end.
        block = 120
        p = np.max(np.abs(y), axis=1)
        p = np.maximum.reduceat(p, np.arange(0, len(p), block))
        gain = .756 / np.maximum(.756, p * 1.12)
        for i in range(len(gain) - 2, -1, -1):
            gain[i] = min(gain[i], gain[i + 1] + .055)
        for i in range(1, len(gain)):
            gain[i] = min(gain[i], gain[i - 1] + .011)
        control = np.minimum(np.r_[1, gain], np.r_[gain, 1])
        curve = np.linspace(control[:-1], control[1:], block, axis=-1, endpoint=False)
        y *= curve.ravel()[:len(y), None] * 1.12
        return y


def render(score, frames=LENGTH):
    """Return (sample, channel) float32 audio for a display-order frame count."""
    studio = _Studio(score, round(frames * RATE / FPS))
    for track, play in (("strings", studio.strings), ("zither", studio.zither),
                        ("flute", studio.flute), ("bass", studio.bass),
                        ("effects", studio.effect), ("claps", studio.clap),
                        ("hats", studio.hat), ("kicks", studio.kick)):
        for event in score.get(track, ()):
            play(*event)
    studio.hall()
    return studio.finish()


def _write_pcm(path, audio):
    """Pack stereo signed 24-bit samples little-endian in bounded chunks."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".partial")
    with wave.open(str(tmp), "wb") as wav:
        wav.setparams((2, 3, RATE, len(audio), "NONE", "NONE"))
        for i in range(0, len(audio), RATE):
            pcm = np.rint(audio[i:i + RATE] * 8388607).astype("<i4")
            wav.writeframesraw(pcm.view(np.uint8).reshape(-1, 4)[:, :3].tobytes())
    tmp.replace(path)


def build():
    """Render the local arrangement. Only its synthesizer belongs in source control."""
    score = json.loads(Path("private/score.json").read_text(encoding="utf8"))
    path = OUTPUT / "XCM-Ink-Soundtrack.wav"
    _write_pcm(path, render(score))
    return path
