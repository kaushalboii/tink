"""45-second Carnatic/Sangam score centered on Sa = D (MIDI 62 / 50 / 38)."""
from tink.music.studio import Studio, write_wav_24bit
from tink.timeline import BASENAME, OUTPUT


def composition():
    notes = []

    def add(start, kind, dur, pitch, level, pan=0.0, bend=0.0):
        notes.append((start, kind, dur, pitch, level, pan, bend))

    # Continuous warm tanpura drone (Sa - Pa - Sa) across all 45 seconds
    for s in (0.0, 5.2, 10.4, 15.6, 20.8, 26.0, 31.2, 36.4, 40.5):
        add(s, "tanpura", 6.2, 38, 0.14, -0.22)   # Low Sa (D2)
        add(s + 1.3, "tanpura", 5.8, 45, 0.11, 0.24)  # Pa (A2)
        add(s + 2.6, "tanpura", 5.6, 50, 0.09, 0.0)   # Mid Sa (D3)

    # U01 (0–5s): Opening temple bell & delicate kolam veena harmonics
    add(0.35, "bell", 4.6, 74, 0.22, 0.12)
    add(1.15, "veena", 2.2, 62, 0.18, -0.28)
    add(1.95, "veena", 2.2, 69, 0.17, 0.22)
    add(2.85, "veena", 2.6, 74, 0.18, -0.15, bend=1.5)
    add(3.95, "bell", 3.4, 81, 0.13, -0.25)

    # U02 (5–12s): Neydal — ocean surf + pensive Karaharapriya-inspired kuzhal/veena
    add(4.8, "surf", 7.8, 0, 0.20, -0.35)
    add(5.3, "surf", 7.4, 0, 0.16, 0.35)
    neydal_flute = (
        (5.7, 1.5, 69, 0.17, 0.15, -1.0),
        (7.1, 1.3, 67, 0.15, 0.18, 0.8),
        (8.3, 1.4, 65, 0.16, 0.12, -0.6),
        (9.6, 2.0, 62, 0.18, 0.08, 1.2),
    )
    for st, dur, p, lvl, pan, b in neydal_flute:
        add(st, "kuzhal", dur, p, lvl, pan, bend=b)
    for st, p in ((6.0, 50), (7.6, 53), (9.2, 57), (10.7, 50)):
        add(st, "veena", 2.3, p, 0.15, -0.32, bend=-0.8)

    # U03 (12–19s): Kurinji — misty Mohanam pentatonic (D E F# A B) + high waterfall hiss
    add(11.8, "wind", 7.6, 0, 0.09, 0.30)
    kurinji_seq = (
        (12.3, 1.0, 62, 0.15), (13.2, 0.9, 64, 0.16), (14.0, 1.2, 66, 0.17),
        (15.2, 1.0, 69, 0.18), (16.2, 1.1, 71, 0.17), (17.3, 1.8, 74, 0.19),
    )
    for i, (st, dur, p, lvl) in enumerate(kurinji_seq):
        add(st, "kuzhal", dur + 0.25, p, lvl, -0.2 + i * 0.08, bend=0.7)
        add(st + 0.18, "veena", 1.8, p - 12, lvl * 0.72, 0.28 - i * 0.08)
    add(14.8, "bell", 3.2, 86, 0.11, 0.42)
    add(17.1, "bell", 3.4, 81, 0.12, -0.38)

    # U04 (19–26s): Marudam — luminous dawn + gentle mridangam pulse + bright kuzhal
    add(19.2, "bell", 3.6, 74, 0.14, 0.0)
    for beat in range(12):
        st = 19.6 + beat * 0.52
        pitch = 50 if beat % 4 == 0 else (55 if beat % 2 == 0 else 57)
        lvl = 0.20 if beat % 4 == 0 else 0.11
        add(st, "mridangam", 0.55, pitch, lvl, 0.18 if beat % 2 else -0.18)
    marudam_mel = (
        (19.5, 0.85, 66, 0.16), (20.3, 0.8, 69, 0.17), (21.05, 0.85, 71, 0.17),
        (21.9, 1.0, 74, 0.19), (22.9, 0.9, 73, 0.16), (23.75, 1.1, 71, 0.16),
        (24.75, 1.4, 69, 0.17),
    )
    for st, dur, p, lvl in marudam_mel:
        add(st, "kuzhal", dur + 0.18, p, lvl, -0.14, bend=0.6)
    for i, p in enumerate((62, 66, 69, 74, 78, 74)):
        add(20.0 + i * 0.85, "veena", 1.7, p, 0.12, 0.30)

    # U05 (26–33s): Mullai — monsoon rain, thunder flashes (28.47s & 30.93s), peacock & nadaswaram
    add(25.7, "rain", 7.8, 0, 0.16, 0.0)
    add(28.35, "thunder", 3.4, 0, 0.34, -0.28)
    add(30.82, "thunder", 3.2, 0, 0.30, 0.32)
    add(27.0, "peacock", 1.35, 81, 0.13, -0.45)
    add(29.8, "peacock", 1.25, 84, 0.11, 0.48)
    # Expressive monsoon nadaswaram phrases
    for st, dur, p, b in (
        (26.5, 1.6, 62, -1.0),
        (28.1, 1.4, 65, 1.2),
        (29.4, 1.5, 67, -0.8),
        (30.9, 1.9, 69, 1.4),
    ):
        add(st, "nadaswaram", dur, p, 0.135, 0.08, bend=b)
    for beat in range(10):
        st = 26.8 + beat * 0.58
        add(st, "mridangam", 0.52, 48 if beat % 3 == 0 else 53, 0.17 if beat % 3 == 0 else 0.10, -0.22)

    # U06 (33–40s): Palai — arid sweeping wind + sparse dry low veena bends
    add(32.7, "wind", 7.8, 0, 0.22, -0.32)
    add(33.1, "wind", 7.2, 0, 0.18, 0.36)
    for st, p, b in ((33.8, 50, -1.5), (35.5, 51, 1.0), (37.2, 48, -1.2), (38.8, 50, -0.5)):
        add(st, "veena", 2.8, p, 0.18, 0.10, bend=b)
    add(36.2, "kuzhal", 2.6, 62, 0.10, -0.25, bend=-1.0)

    # U07 (40–45s): Closing resolution — temple bell & Sa chord fading gracefully
    add(40.2, "bell", 4.6, 74, 0.24, 0.0)
    add(40.8, "veena", 3.6, 62, 0.16, -0.20)
    add(41.15, "veena", 3.4, 69, 0.14, 0.20)
    add(41.6, "bell", 3.3, 86, 0.10, -0.18)
    return notes


def build():
    studio = Studio()
    notes = composition()
    for note in notes:
        studio.play(note)
    path = OUTPUT / f"{BASENAME}-Soundtrack.wav"
    write_wav_24bit(path, studio.master())
    print(f"Synthesized {len(notes)} musical & nature events -> {path}", flush=True)
    return path
