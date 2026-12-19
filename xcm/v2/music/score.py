"""Orchestral study in D. Cue points use seconds on the untrimmed picture clock.

The bass and sustained treble notes follow broad peaks heard in the mix.
Voicings, figures, connective melody, foley and the ending are authored here.
All pitches are MIDI numbers. The word 'time' always denotes picture time.
"""

from math import sin, pi
from typing import NamedTuple

from xcm.v2.timeline import IN, FPS


class Note(NamedTuple):
    start: float
    kind: str
    duration: float
    pitch: float
    level: float
    pan: float


class Score:
    def __init__(self):
        self.notes = []

    def add(self, time, kind, duration, pitch, level, pan=0.):
        self.notes.append(Note(time - IN/FPS, kind, duration, pitch, level, pan))

    def harmony(self, time, duration, pitches, level, kind="bow"):
        # Cellos to the right of the stage, sopranos to the left.
        for i, key in enumerate(pitches):
            pan = .36 - i*.72 / (len(pitches)-1)
            self.add(time + .018*i, kind, duration+.28, key,
                     level * (1-.056*i), pan)

    def line(self, time, step, kind, notes, level, pan=0.):
        """Each pair is a pitch and a duration in beats. Zero pitch means rest."""
        for i, item in enumerate(notes):
            key, length = item if isinstance(item, tuple) else (item, 1)
            if key:
                relative = 1.0 + .10*sin(2.5*i)
                if kind in ("bell", "piano", "zheng"):
                    span = (1.15 if kind == "zheng" else 2.12)
                elif kind == "spiccato":
                    span = max(.125, min(.34, step*length))
                else:
                    span = step * length + (.088 if kind == "dizi" else .15)
                self.add(time, kind, span, key, level*relative, pan)
            time += length*step

    def ripple(self, time, span, chord, level):
        for i, key in enumerate(chord):
            u = i / (len(chord)-1)
            self.add(time + span*u, "bell", 1.5, key, level*(.76+.24*sin(pi*u)), .48-u)

    def ostinato(self, start, end, keys, count, level, drums=False):
        step = (end-start)/count
        for i in range(count):
            beat = start+step*i
            pitch = keys[i%len(keys)]
            accent = (1., .59, .77, .52, .9, .54, .87, .55)[i%8]
            self.add(beat, "spiccato", step+.12, pitch, level*accent, -.34)
            if drums and i%4 == 0:
                self.add(beat, "drum", .73, 32 if i%8 == 0 else 36, .36*accent, .24)

    def opening(self):
        # U01. Two opposed voices over an open fifth give way to the D drone.
        self.harmony(2.84, 1.22, [43, 55, 62, 71, 74], .19)
        self.harmony(3.88, 2.55, [45, 52, 65, 69, 74], .16)
        self.harmony(5.58, 2.98, [37, 49, 57, 65, 69], .14, "horn")
        self.harmony(6.63, 2.15, [36, 48, 55, 67, 72], .16)
        self.add(3.17, "gong", 3.4, 49, .27)
        self.add(4.12, "whoosh", 1.83, 39, .29, -.63)
        self.add(5.18, "wind", 3.4, 45, .29, .54)
        self.add(5.53, "impact", 2.32, 29, .63)
        self.add(6.46, "foam", 2.45, 42, .13, .64)
        self.add(7.15, "impact", 2.28, 32, .71)
        self.add(7.33, "whoosh", 1.91, 35, .31, -.7)
        self.line(7.52, .36, "dizi", [(81, 3), (86, 4), (81, 2), (85, 2), (83, 4)],
                  .105, .23)
        self.harmony(8.37, 2.68, [38, 50, 57, 62, 69, 74], .19)
        self.harmony(10.3, 1.16, [33, 52, 61, 69, 76], .19)
        # U02. The fall to B flat, a sprout and a high resolving reed.
        self.harmony(11.38, 1.67, [43, 52, 59, 64, 71, 76], .18)
        self.harmony(12.94, 3.24, [34, 46, 53, 62, 69, 70], .165)
        self.line(13.02, .41, "dizi", [86, (81, 2), 84, (81, 3), (86, 4)], .145, -.21)
        self.add(11.35, "impact", 1.58, 37, .59)
        self.add(11.72, "whoosh", 1.47, 54, .13, -.51)
        self.add(12.57, "wind", 1.84, 43, .19, .42)
        self.add(13.24, "foam", 1.8, 52, .1, .68)
        self.ripple(13.53, 1.2, [65, 69, 74, 77, 81, 86, 89, 93], .11)
        self.line(14.84, .24, "zheng", [58, 65, 69, 72, 74, 77], .125, -.23)
        self.add(15.3, "chime", 1.56, 98, .085, .63)

    def conflict(self):
        # U03. A sustained cloud breaks into quick, offbeat string figures.
        self.harmony(16.04, 2.82, [34, 46, 62, 65, 70, 76], .13)
        self.harmony(18.54, 3.77, [36, 48, 55, 64, 72, 79], .17)
        self.harmony(20.92, 1.59, [48, 55, 66, 72], .21, "horn")
        self.add(16.29, "wind", 4.9, 40, .32, -.35)
        self.add(16.93, "impact", 1.72, 28, .41)
        self.add(17.18, "foam", 3.42, 38, .085, .68)
        self.line(17.44, .34, "bow", [76, 77, 80, 81, 79, 78, 79, 76, 77, 80, 81, 82], .113, -.45)
        self.ostinato(18.17, 22.95, [48,55,60,55,48,56,60,55], 24, .2, True)
        for i, when in enumerate((18.73, 19.49, 19.95, 20.41, 21.20, 21.55, 22.19, 23.65)):
            p = (-1)**i*.58
            self.add(when-.24, "whoosh", .44, 40, .34, p)
            self.add(when, "impact", .65, 39+i%3, .48, -.24*p)
            self.add(when+.02, "gong", .77, (71, 79, 73)[i%3], .174, -p)
            self.add(when, "chime", .77, 91+i, .103, p)
        self.add(21.46, "cymbal", 1.8, 54, .137, -.25)
        self.harmony(22.31, 3.83, [45, 52, 59, 64, 69, 72], .198)
        self.line(22.8, .62, "horn", [(59, 2), 62, (57, 3), (52, 2)], .193, .02)
        self.add(23.1, "wind", 2.17, 46, .11)
        self.add(24.52, "impact", 1.73, 30, .57)
        self.add(24.65, "gong", 2., 51, .24)
        self.harmony(25.62, 3.99, [38, 50, 57, 69, 74], .21)
        # U04. A gathering low roar. Darkness swells over the battlefield.
        self.harmony(26.86, 2.75, [38, 50, 57], .12, "horn")
        self.add(26.1, "whoosh", 3.22, 34, .23, -.49)
        self.add(27.3, "roar", 2.79, 31, .16, .45)
        self.add(28.43, "wind", 3.03, 40, .29, .26)
        self.harmony(29.56, 3.93, [31, 43, 53, 58, 65, 70, 74], .236)
        self.harmony(29.24, 3.31, [43, 50, 58, 65], .216, "horn")
        self.harmony(33.42, 3.99, [33, 45, 52, 60, 64, 72], .24)
        self.harmony(34.19, 2.99, [45, 55, 60, 67, 76], .174, "horn")
        self.line(29.38, .76, "bow", [(69, 2), 70, 74, (70, 2), 72, 76, 79, 76], .19, -.3)
        self.ostinato(29.53, 33.48, [43, 50, 53, 50, 43, 53, 58, 50], 16, .152, True)
        self.ostinato(33.48, 37.34, [45, 52, 55, 52, 45, 55, 60, 52], 16, .21, True)
        for i, when in enumerate([29.5, 31.11, 32., 32.76, 33.8, 35.05, 36.26]):
            self.add(when-.62, "whoosh", 1.16, 39, .351, .49*(-1)**i)
            self.add(when, "impact", 1.47, 29+i%4, .64)
        self.add(31.52, "cymbal", 2., 41, .15)
        self.add(32.02, "roar", 1.87, 40, .315, .24)
        self.add(34.61, "roar", 2.48, 34, .396, -.16)
        self.add(35.32, "gong", 2., 44, .26)

    def interlude(self):
        # U05. A cadence to D minor, then the long wipe into the lotus pond.
        self.harmony(37.31, 3.89, [38, 45, 50, 57, 62, 65, 69], .247)
        self.harmony(37.46, 1.55, [45, 57, 62, 65], .236, "horn")
        self.add(37.43, "impact", 2.2, 26, .94)
        self.add(37.45, "roar", 1.2, 39, .33)
        self.add(37.68, "whoosh", 1.36, 40, .43, -.32)
        self.add(38.28, "cymbal", 1.9, 49, .19, .41)
        self.add(38.78, "wind", 3.76, 39, .25, .52)
        self.add(39.49, "whoosh", 2.22, 41, .28, -.34)
        self.add(40.58, "impact", 2.03, 29, .61)
        self.harmony(40.76, 2.85, [38, 57, 64, 65, 69], .101)
        self.add(41.41, "wind", 1.66, 36, .16)
        self.add(42.63, "chime", 1.79, 86, .14)
        # U06. The exposed flute turns in sixths above the distant bells.
        self.add(43.09, "foam", 1.68, 33, .146, .5)
        self.add(44.22, "whoosh", 1.25, 37, .24, -.32)
        self.add(44.59, "foam", 1.43, 42, .105, -.45)
        self.add(45.05, "bell", 3.24, 81, .229)
        self.add(45.38, "bell", 3.19, 86, .121, .43)
        self.harmony(45.21, 3.25, [57, 62, 69, 74], .059)
        self.harmony(48.23, 1.56, [55, 62, 67, 71], .078)
        self.harmony(49.84, 2.12, [50, 57, 62, 71], .082)
        self.harmony(51.72, 2.13, [50, 57, 62, 65, 69], .103)
        self.line(45.97, .24, "dizi", [(86,4), 81, 84, (81,3), 77, (79,2),
                                      (83,3), 88, (86,4), 83, 86, (81,4), (74,4)], .152, -.125)
        self.line(47.4, .38, "zheng", [62, 69, 74, 76, 79, 83, 86, 88, 86, 83], .119, .36)
        for time, note in [(47.84, 95), (48.12, 93), (49.91, 99), (50.01, 98), (51.26, 93)]:
            self.add(time, "bird", .188, note, .038, .65)
        self.add(49.25, "wind", .54, 31, .074)
        self.add(50.9, "wind", .37, 34, .09)
        self.add(52.32, "wind", .48, 34, .12)
        self.add(52.5, "drum", .86, 37, .2)

    def village(self):
        # U07. The survivors' theme rises to the upper strings in F.
        for a, b, chord in [
            (53.35,55.43,[41,53,57,60,69,74]), (55.43,57.3,[46,53,58,65,70,74]),
            (57.30,59.25,[36,48,55,64,67,72]), (59.25,62.96,[46,53,58,65,70,74]),
            (62.96,66.74,[36,48,52,55,64,67,76]), (66.74,70.37,[41,48,53,60,69,72,77]),
        ]:
            self.harmony(a, b-a, chord, .117+(a-53.35)*.006)
            self.line(a, .16, "piano", chord[1:4], .165, .31)
            self.add(a-.01, "piano", 2., chord[0], .26)
        self.line(53.35, .484, "bow", [69,72,(76,2),74,(70,2),69,72,76,(79,2)], .142, -.48)
        self.line(59.19, .468, "dizi", [(74,3),77,74,72,(74,2),76,74,(79,3),76,74,72,
                                        (77,3),81,79,77,(81,3)], .152, -.17)
        self.line(59.28, .474, "horn", [(58,4),(62,2),(65,2),(64,5),62,60,62,(65,6)], .115, .11)
        self.line(59.28, .236, "zheng", [58,65,70,74,77,74,70,65]*2 +
                  [60,64,67,72,76,72,67,64]*2, .081, .39)
        self.add(55.72, "wind", 2.84, 43, .09, .53)
        for t in (57.42, 59.85, 64.96, 65.33):
            self.add(t, "bird", .147, 97, .046, -.58)
        self.add(60.29, "chime", .83, 89, .084, .54)
        self.add(66.33, "foam", 2.62, 45, .091, -.43)
        self.ripple(66.84, 1.26, [53,60,65,69,72,77,81,84,89], .122)

    def healing(self):
        # U08. The warm theme contracts into a high point in the pupil.
        self.harmony(67.2, 2.91, [53, 60, 65, 69], .137, "horn")
        self.add(67.7, "whoosh", 1.7, 50, .159, .62)
        self.add(68.07, "bell", 2., 77, .146, .51)
        self.add(69.19, "whoosh", 1.79, 43, .3, -.46)
        self.ripple(69.47, 1.2, [69,72,74,77,81,84,86,89,93,98], .128)
        self.add(70.44, "gong", 2.18, 57, .32)
        self.add(70.49, "impact", 1.42, 33, .54)
        self.harmony(70.3, 2.61, [38, 45, 57, 62, 69, 74], .205)
        self.harmony(72.89, 1.93, [46, 53, 58, 65, 70, 77], .182)
        self.harmony(74.82, 3.2, [36, 48, 55, 60, 64, 72, 76], .194)
        self.line(70.28, .3125, "dizi", [84,86,81,86,(88,2),86,84,(81,2),77,81,79,77,74,76,
                                        (79,3),84,(79,2),76,74], .136)
        self.line(70.45, .309, "piano", [50,57,62,69,74,69,62,57,46,53,58,65,70,74,
                                        48,55,60,67,72,76,79,76,72,67], .13, .34)
        self.add(72.04, "foam", 2.62, 41, .114, -.68)
        self.add(73.92, "whoosh", 1.53, 38, .184, .46)
        self.harmony(75.3, 2.45, [43, 55, 60, 64, 67], .142, "horn")
        self.add(75.85, "chime", 1.34, 96, .104)
        self.add(76.5, "wind", 2.5, 32, .273)

    def ruse(self):
        # U09–10. Two bass statements give way to the whispered rumor.
        self.harmony(77.71, 3.61, [38, 45, 50, 57, 65, 69], .209)
        self.harmony(77.97, 3.25, [38, 45, 57, 62, 69], .178, "horn")
        self.harmony(81.24, 2.56, [34, 46, 53, 62, 65, 74], .214)
        self.harmony(83.72, 2.15, [33, 45, 57, 61, 64, 73], .208, "horn")
        self.harmony(85.68, 2.91, [38, 50, 53, 57, 65, 69, 74], .185)
        self.ostinato(77.65, 81.3, [50, 57, 62, 65, 50, 57, 62, 69], 16, .238, True)
        self.ostinato(81.3, 84.91, [46, 53, 58, 65, 46, 58, 62, 69], 16, .24, True)
        self.add(77.21, "whoosh", 1.43, 38, .33, -.7)
        for t in (77.86, 79.15, 80.37, 81.83, 83.97, 85.47):
            self.add(t, "impact", 1.19, 28, .64)
        self.add(78.14, "roar", 2.59, 36, .39)
        self.add(80.82, "roar", 1.51, 47, .26, -.46)
        self.add(81.54, "whoosh", 1.4, 44, .34, .59)
        self.add(82.44, "wind", 2.12, 35, .25, -.4)
        self.add(83.48, "cymbal", 1.54, 42, .18, .26)
        self.add(84.4, "roar", 1.74, 39, .38)
        self.add(85.19, "whoosh", 1.25, 32, .46, -.33)
        self.line(86.18, .205, "zheng", [74,76,77,81,77,74,69,65,62,57,62,65], .188, .37)
        self.line(86.08, .392, "dizi", [(76, 2),77,74,(69, 2),74,77], .174, -.35)
        self.add(86.09, "foam", .42, 35, .18, -.69)
        self.add(87.43, "foam", .51, 34, .152, .66)
        self.harmony(88.55, 3.92, [34,46,53,58,62,69,74], .241)
        self.ostinato(88.55, 92.41, [58,65,70,74,70,65,70,77], 16, .211, True)
        self.ripple(89.67, .76, [58,65,70,74,77,81,86], .138)
        self.add(90, "gong", 2.1, 58, .262)
        self.add(90.03, "impact", 1.58, 32, .506)
        self.line(89.8, .33, "horn", [53,58,62,65,(70,2),69,65], .181)

    def dawn(self):
        # U11. Red sweeps, small explosions and the double firework crescendo.
        self.add(91.01, "whoosh", 1.9, 43, .367, .52)
        for t in (92.4,93.07,93.72,94.36,95.21):
            self.add(t-.37, "whoosh", .9, 39, .31, .68*sin(t*4))
            self.add(t, "drum", .66, 39, .42)
        self.harmony(92.42, 1.96, [31,43,50,55,59,67,71,74], .222)
        self.harmony(94.35, 1.79, [33,45,52,57,61,64,73,76], .237)
        self.ostinato(92.38, 94.29, [43,50,55,59], 12, .225)
        self.ostinato(94.29, 96.05, [45,52,57,61,64,69,73,76], 16, .23)
        self.line(92.39, .454, "dizi", [71,74,79,81,76,81,85,(88,2)], .17, -.22)
        for i in range(21):
            t = 94.13 + i*.107 + .032*sin(i*11.15)
            self.add(t, "pop", .24, 47 + (i*7)%30, .21+.08*sin(31*i), .73*sin(i))
        self.add(95.64, "impact", 2.53, 27, .87)
        self.add(95.74, "cymbal", 2.43, 46, .19)
        self.add(96.05, "chime", 1.71, 86, .286)
        self.harmony(96.07, 4.27, [38,45,50,53,57,65,69,74], .247)
        self.harmony(96.08, 3.99, [50,57,62,65], .146, "horn")
        self.line(96.1, .292, "piano", [50,57,62,65,69,74,77,74,69,65,69,74,77,81], .23, .32)
        self.line(96.17, .365, "dizi", [(81,2),77,81,85,86,85,81,76,77,(81,2)], .153)
        for i, t in enumerate((97.36,98.17,98.59,99.17,99.72,100.63,101.18,101.88)):
            pan = .67*sin(4.7*i)
            self.add(t, "flare", .69, 73+2*i, .084, pan)
            self.add(t+.66, "pop", .87, 39-i%3, .347, pan)
            for j in range(3):
                self.add(t+.72+j*.103, "pop", .16, 57+j*7, .105, .57*sin(i+j))
        # U12. The theme opens into a broad raised fourth, then resolves for U13.
        for start, end, chord in (
            (100.28,103.71,[34,46,53,58,65,70,74,77]),
            (103.71,107.28,[31,43,50,55,59,67,71,74]),
            (107.28,109.04,[34,46,53,58,65,70,74,77]),
            (109.04,110.84,[36,48,55,60,64,67,72,76]),
        ):
            self.harmony(start, end-start, chord, .257)
            self.harmony(start, end-start, chord[1:5], .174, "horn")
            self.ostinato(start, end, chord[1:5], 16 if end-start>3 else 8, .179, True)
            self.line(start, .18, "piano", chord[1:], .178, .32)
        self.line(100.33, .445, "bow", [74,77,(81,2),79,77,(74,2),71,74,(79,3),81,83,86,
                                       (81,2),77,74,76,79,84,88], .198, -.25)
        self.ripple(102.12, 2.33, [53,58,62,65,70,74,77,81,86,89,93], .154)
        self.ripple(103.96, 1.82, [67,71,74,78,81,83,86,91,95], .161)
        self.add(102.34, "wind", 3.83, 47, .25, -.52)
        self.add(103.66, "foam", 2.24, 41, .145, .53)
        self.add(104.31, "whoosh", 1.78, 39, .26, -.62)
        self.add(105.72, "whoosh", 1.06, 34, .38, .63)
        self.add(106.12, "impact", 1.77, 27, .84)
        self.add(106.16, "gong", 1.7, 57, .31)
        self.add(106.22, "cymbal", 2.25, 43, .149)
        self.add(107.18, "whoosh", 1.41, 47, .383, -.67)
        self.add(108.26, "whoosh", 1.17, 33, .372, .51)
        self.add(109.09, "roar", 1.72, 33, .26)
        self.add(109.51, "wind", 1.97, 40, .312, .51)
        self.add(110.17, "whoosh", .94, 35, .528, -.52)
        self.add(110.63, "impact", 2.41, 26, .987)
        self.add(110.65, "gong", 2.76, 50, .373)
        self.add(110.79, "cymbal", 2., 45, .147)
        self.harmony(110.83, 2.97, [38,45,50,57,62,66,69,74], .214)
        self.line(111.03, .251, "zheng", [50,57,62,66,69,74], .201, .25)
        self.add(111.39, "bell", 3.1, 81, .246)
        self.add(112.27, "bell", 2.1, 86, .162, .26)
        self.add(112.29, "chime", 1.8, 93, .132, -.24)


def composition():
    score = Score()
    score.opening()
    score.conflict()
    score.interlude()
    score.village()
    score.healing()
    score.ruse()
    score.dawn()
    return sorted(score.notes)
