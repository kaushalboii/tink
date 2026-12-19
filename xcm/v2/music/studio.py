"""A small stereo scoring stage. All resonances, noise and room responses are synthesized."""

from functools import lru_cache
from math import sqrt

import numpy as np
from scipy import signal

from xcm.sound import RATE, TAU
from xcm.v2.timeline import SAMPLES

_TABLE = 8192


@lru_cache(maxsize=96)
def _tone(kind, register):
    """Bow, reed and brass harmonic spectra at a half-octave reference pitch."""
    f = 440 * 2 ** (register / 2)
    a = np.zeros(_TABLE, dtype="f")
    phase = np.arange(_TABLE) * (TAU / _TABLE)
    for k in range(1, min(63, int(13500/f))+1):
        hz = f*k
        if kind == "horn":
            level = (.47 + 1.1*np.exp(-((hz-600)/410)**2)) * k**-.91
            level /= 1 + (hz/1900)**2
        elif kind == "dizi":
            level = (1., .42, .19, .16, .05, .04, .014, .01)[k-1] if k <= 8 else 0.
        else:
            body = .83 + .61*np.exp(-((hz-650)/325)**2)
            bridge = .75 + 1.2*np.exp(-((hz-2630)/870)**2)
            level = body * bridge * k**-1.09 / (1 + (hz/5200)**2)
        if level:
            a += np.sin(k * phase + k**1.74 * .24) * level
    return a / a.std()


def _window(t, attack, release):
    a = np.minimum(1., np.minimum(t / attack, (t[-1]-t) / release))
    return .5 - .5*np.cos(3.14159265*a)


def _phase(hz):
    return np.cumsum(hz, dtype=np.float64) * (TAU / RATE)


class Stage:
    def __init__(self, samples=SAMPLES, seed=260213):
        self.rng = np.random.default_rng(seed)
        self.mix = np.zeros((samples, 2), dtype="f")
        self.room = np.zeros(samples, dtype="f")

    def _add(self, start, y, gain, pan, send=.25):
        k = round(start * RATE)
        a, b = max(k, 0), min(k+len(y), len(self.mix))
        if a >= b:
            return
        x = y[a-k:b-k] * gain
        self.mix[a:b, 0] += x*sqrt(1-pan)
        self.mix[a:b, 1] += x*sqrt(1+pan)
        self.room[a:b] += send*x

    def _noise(self, t, lo, hi):
        raw = self.rng.standard_normal(t.size, dtype="f")
        band = signal.butter(2, [lo, hi], btype="bandpass", fs=RATE, output="sos")
        y = signal.sosfilt(band, raw).astype("f")
        return y / (y.std()+1e-9)

    def _wind(self, kind, start, t, hz, amp, pan):
        """A phrase is played by an ensemble with independent tuning and bowing."""
        reed = kind == "dizi"
        horn = kind == "horn"
        fast = kind == "spiccato"
        if fast:
            env = _window(t, .018, .13) * np.exp(-3.6*t)
        else:
            attack = .046 if reed else .121 if horn else .29
            env = _window(t, min(attack, .28*t[-1]), .14 if reed else .25)
            env *= .72 + .39*np.sin(2.45*t / t[-1])
        table = _tone(kind, round(2*np.log2(hz/440)))
        band = self._noise(t, 1050, 6900)
        breath = (.038 + .26*np.exp(-28*t)) if reed else .009 if horn else .026
        self._add(start, env * breath * band, amp, pan, .38)
        players = 1 if reed else 2 if horn or fast else 4
        for i in range(players):
            err = i / max(1, players-1) - .5 if players > 1 else 0.
            vibrato = np.sin(TAU*self.rng.uniform(4.7, 5.9)*t + self.rng.uniform(0, TAU))
            bend = 1 - (.018 if reed else .008) * np.exp(-29*t)
            bend += (.010 if reed else .002 if horn else .004) * vibrato * (1.-np.exp(-6*t))
            bend += .012*err + .0015*np.sin(t*5 + i*1.2)
            # One period per cycle. Fractional reads allow gentle portamento.
            index = np.cumsum(bend, dtype=np.float64)*(hz*_TABLE/RATE)
            index += self.rng.uniform(0, _TABLE)
            base = index.astype("i")
            fraction = (index - base).astype("f")
            wave = (1-fraction)*table[base%_TABLE] + fraction*table[(base+1)%_TABLE]
            wave *= env * (1 + .054*vibrato)
            self._add(start+i*.009, wave, amp/sqrt(players), pan+err*.74, .54)
            if reed:
                self._add(start+.102, wave, amp*.135, -.63, .72)

    def _string(self, kind, start, t, hz, amp, pan):
        """Inharmonic modes of plucked string, piano wire or suspended chime."""
        bell = kind == "bell"
        ratios = (1., 2.01, 2.706, 3.61, 4.83, 6.1, 7.14) if bell else range(1, 15)
        loss = {"piano": 1.81, "bell": 1.25, "zheng": 2.42}[kind]
        y = np.zeros_like(t)
        for k, r in enumerate(ratios, 1):
            if r*hz > 17100:
                break
            ratio = r if bell else r * sqrt(1+.00021*r*r)
            mode = np.sin(TAU*hz*ratio*t + .58*np.sin(t*3.6)*k)
            level = (1/k**1.22 if bell else np.sin(.24*np.pi*k)/k**1.15)
            y += level * mode * np.exp(-(loss+.34*k)*t)
        y += .19*self._noise(t, 1250, 8200)*np.exp(-114*t)
        y *= _window(t, .002, .082)
        self._add(start, y, amp*1.65, pan, .71)
        self._add(start+.024, y, amp*.31, -pan, .41)

    def _fx(self, kind, start, t, hz, amp, pan):
        """Foley, drums and brief diegetic color, all aligned with picture beats."""
        u = t/t[-1]
        edge = _window(t, .003, min(.16, .24*t[-1]))
        if kind in ("drum", "impact", "pop"):
            pop = kind == "pop"
            drum = kind == "drum"
            hz = hz*(1 + .78*np.exp(-39*t) + .43*np.exp(-9*t))
            y = np.zeros_like(t)
            for j, f in enumerate((1., 1.59, 2.15, 2.92, 4.28)):
                y += np.sin(_phase(hz*f))*np.exp(-(3.4+j*1.5)*u)/(1+j)
            y += self._noise(t, 630, 8400)*np.exp(-63*t)*(.99 if pop else .36)
            y += self._noise(t, 55, 250)*np.exp(-5*u)*(.15 if drum else .82)
            y = np.tanh(y*1.5)
        elif kind == "gong":
            y = np.zeros_like(t)
            for k, ratio in enumerate((1., 1.06, 1.46, 1.92, 2.43, 2.76, 4.13, 6.96, 9.14)):
                phase = _phase(ratio*hz*(1 + .021*np.exp(-6*t)))
                y += np.sin(phase)*np.exp(-(2.8+.4*k)*u)/(1+k*.44)
            y += self._noise(t, 550, 7200)*np.exp(-7*u)*.27
        elif kind in ("whoosh", "wind", "foam", "cymbal"):
            lo, hi = {"whoosh": (95, 780), "wind": (44, 315), "foam": (680, 3400),
                      "cymbal": (2700, 14000)}[kind]
            air = self._noise(t, lo, hi)
            if kind == "cymbal":
                y = air*np.exp(-3.9*u)*(1+.09*np.sin(100*t))
            else:
                y = (air + .36*self._noise(t, lo*3, hi*2)) * np.sin(np.pi*u)**2
                y *= .88+.12*np.sin(22*t)
                self._add(start+.038, y*edge, amp*.54, -pan, .43)
        elif kind == "roar":
            p = _phase(hz*(1+.15*np.sin(4*u)+.044*np.sin(111*t)-.32*u))
            y = 1.6*np.sin(p)+.61*np.sin(2*p)+.42*np.sin(p*3.04)
            y = (np.tanh(y*2.3)+.57*self._noise(t, 160, 920))*np.sin(np.pi*u)
        elif kind == "chime":
            y = (.84*np.sin(TAU*hz*t) + .37*np.sin(TAU*hz*1.57*t))*np.exp(-6*u)
        elif kind in ("bird", "flare"):
            bend = np.sin(4*u) if kind == "bird" else u**.7
            phase = _phase(hz*(1+.54*bend+.04*np.sin(t*65)))
            y = np.sin(phase)*np.sin(np.pi*u)**2
            if kind == "flare":
                y += .36*self._noise(t, 200, 2750)*np.sin(np.pi*u)
        else:
            raise ValueError(kind)
        self._add(start, edge*y, amp, pan, .48)

    def play(self, event):
        start, kind, length, midi, amp, pan = event
        hz = 440 * 2**((midi-69)/12)
        t = np.arange(round(length*RATE), dtype="f")/RATE
        if kind in ("bow", "spiccato", "dizi", "horn"):
            instrument = self._wind
        elif kind in ("zheng", "bell", "piano"):
            instrument = self._string
        else:
            instrument = self._fx
        instrument(kind, start, t, hz, amp, pan)

    def diffuse(self):
        """Two different simulated room responses with common early reflections."""
        t = np.arange(2*RATE, dtype="f") / RATE
        for ch in (0, 1):
            ir = self._noise(t, 170, 5300) * np.exp(-3.44*t)*_window(t, .106, .38)
            ir *= .94/np.linalg.norm(ir)
            for ms, level in ((27, .25), (54, .20), (83, .28), (117, .10), (230, .12)):
                ir[round((ms + ch*7) * RATE/1000)] += level
            # Bound overlap-add memory independently of program length.
            for a in range(0, len(self.room), RATE*8):
                y = signal.fftconvolve(self.room[a:a+RATE*8], ir)
                b = min(a + len(y), len(self.room))
                self.mix[a:b, ch] += y[:b-a]

    def master(self):
        """Slow stereo gain riding followed by a linked gentle saturation."""
        self.diffuse()
        y = self.mix
        block = RATE//8
        points = np.arange(0, len(y), block)
        rms = np.array([np.sqrt((y[i:i+block]**2).mean()) for i in points])
        # Keep the middle interlude much quieter than the two full crescendos.
        ride = np.convolve(np.pad(rms, 10, mode="edge"), np.hanning(21)/10, mode="valid")
        target = .18*np.power(np.maximum(.21, ride), -.41)
        for start in range(0, len(y), RATE*2):
            x = y[start:start+RATE*2]
            gain = np.interp(start+np.arange(len(x)), points, target).astype("f")
            x[:] = .75*np.tanh(x*gain[:, None]/.75)
        y[:2400] *= np.linspace(0, 1, 2400)[:, None]
        y[-RATE:] *= np.linspace(1, 0, RATE)[:, None]
        return y
