"""Original pen-drawn Roman alphabet with bracketed feet and round terminals."""

from xcm.engine import canvas as sk

# Cap height 10. The first and last points of a serif sit on the baseline.
_WIDTHS = {
    **dict.fromkeys("ABDEFGHKLNOPQRSTUVXYZ", 8),
    **dict.fromkeys("Chabdenopquvxy", 7),
    **dict.fromkeys("cgksz", 6),
    **dict.fromkeys("frt", 5),
    **dict.fromkeys("Iijl .,!", 3.5),
    "J": 6, "M": 10, "W": 11, "m": 11, "w": 10, "'": 2.5, ":": 2.5, "©": 11,
}


def roman(canvas, text, x, y, size, color=sk.ColorBLACK, tracking=.9):
    """Set a line of text centered on x, y. Size gives cap height."""
    canvas.save()
    canvas.translate(x, y)
    canvas.scale(size / 10, size / 10)
    width = sum(_WIDTHS[ch] + tracking for ch in text) - tracking
    canvas.translate(-width / 2, -5)
    for ch in text:
        _letter(canvas, ch, color)
        canvas.translate(_WIDTHS[ch] + tracking, 0)
    canvas.restore()


def _letter(c, letter, color):
    hair, bold = .84, 1.85
    p = sk.Paint(Color=color, AntiAlias=True, Style=sk.Paint.kStroke_Style,
                 StrokeJoin=sk.Paint.kRound_Join)
    ink = sk.Paint(Color=color, AntiAlias=True)

    def stroke(x, y, *segments, w=hair):
        path = sk.Path().moveTo(x, y)
        for seg in segments:
            if len(seg) == 6:
                path.cubicTo(*seg)
            elif len(seg) == 4:
                path.quadTo(*seg)
            else:
                path.lineTo(*seg)
        p.setStrokeWidth(w)
        c.drawPath(path, p)

    def serif(x, y=10, r=1.8):
        stroke(x-r, y, (x+r, y))

    def stem(x, y=0, end=10):
        serif(x, y, 1.6)
        stroke(x, y, (x, end), w=bold)
        serif(x, end)

    def dot(x, y, radius=.94):
        c.drawCircle(x, y, radius, ink)

    def bowl(x=3.5, y=6.6, a=2.6, b=3.55):
        p.setStrokeWidth(hair)
        c.drawOval(sk.Rect.MakeLTRB(x-a, y-b, x+a, y+b), p)
        for side in (-1, 1):
            u = x + side * (a-.24)
            c.drawOval(sk.Rect.MakeLTRB(u-.76, y-b*.8, u+.76, y+b*.8), ink)

    if letter in "ilj":
        y = -.4 if letter == "l" else 3.25
        if letter == "j":
            serif(2, y, 1.5)
            stroke(2, y, (2, 11), w=bold)
            stroke(2.5, 10, (2.5, 13.7, -.5, 15, -1.3, 13))
            dot(-1.3, 13)
        else:
            stem(1.8, y)
        if letter != "l":
            dot(1.9, .45)
    elif letter in "ftr":
        if letter == "f":
            stem(2.3, 2)
            stroke(1.8, 2.7, (1.8, -.7, 5, -1, 5.2, .8), w=1.24)
            dot(5.1, .83)
            serif(2.6, 3.4, 2.6)
        if letter == "t":
            stroke(2, 1.1, (2, 8.6), w=bold)
            stroke(1.6, 8, (1.6, 10.5, 3.6, 10.7, 4.9, 9.4))
            serif(2.5, 3.4, 2.35)
        if letter == "r":
            stem(1.6, 3.3)
            stroke(2, 6, (2.4, 3.1, 4.4, 2.4, 5.1, 3.9))
            dot(4.9, 3.9)
    elif letter == "o":
        bowl()
    elif letter in "hnm":
        stem(1.6, -.4 if letter == "h" else 3.3)
        for x in ((5.6, 9.6) if letter == "m" else (5.7,)):
            stroke(x-4.1, 5.7, (x-3.2, 2.3, x, 2.45, x, 4.9), w=1.24)
            stroke(x, 4.45, (x, 10), w=bold)
            serif(x, r=1.45)
    elif letter == "u":
        stem(5.6, 3.3)
        serif(1.45, 3.3, 1.45)
        stroke(1.5, 3.3, (1.5, 8.7), w=bold)
        stroke(1.5, 8.1, (1.1, 11, 4.9, 10.7, 5.6, 7.7), w=1.22)
    elif letter in "bpdq":
        left = letter in "bp"
        stem(1.4 if left else 5.6, -.4 if letter in "bd" else 3.3,
             13.5 if letter in "pq" else 10)
        bowl(3.8 if left else 3.2, 6.6, 2.36, 3.47)
    elif letter in "ec":
        stroke(5.9, 5.3, (5.6, 1.8, 1, 2.3, 1, 6.8),
               (1, 10.4, 4.1, 11.1, 6.1, 8.5), w=1)
        c.drawOval(sk.Rect.MakeXYWH(.03, 3.7, 1.9, 5.72), ink)
        if letter == "c":
            dot(5.3, 4.48)
        else:
            stroke(1, 6.1, (6, 6.1), (5.6, 3.5, 4, 3.2), w=1.13)
    elif letter == "a":
        stroke(.95, 4.63, (2.6, 2, 6, 2.7, 5.72, 5.4), w=1.1)
        dot(1.45, 4.56)
        stroke(5.6, 4.7, (5.6, 9.65), w=bold)
        stroke(5.6, 8.85, (6, 10.7, 7, 9.59))
        stroke(5.3, 5.8, (2.4, 6.14, 1.1, 7, 1.1, 8.4),
               (1, 10.7, 3.7, 10.55, 5.34, 8.5), w=1.19)
        dot(1.34, 8.5, 1.06)
    elif letter == "g":
        bowl(2.9, 5.18, 2.24, 2.11)
        stroke(4.15, 3.5, (6, 2.65))
        dot(5.7, 3.1, .63)
        stroke(1.68, 7, (-1.3, 9.1, 3.9, 8.3, 5, 9.1),
               (7.35, 10.2, 5.95, 13.62, 2.5, 13.52),
               (-.22, 13.52, -.86, 10.96, 1.64, 9.75), w=1)
        stroke(1, 8.85, (5, 9.6), w=1.58)
    elif letter == "k":
        stem(1.6, -.4)
        serif(4.9, 3.3)
        stroke(1.5, 7.6, (5.7, 3.3))
        stroke(3.3, 6.1, (5.7, 10), w=bold)
        serif(5.1, 10, 1.58)
    elif letter in "vwy":
        for x in ((0, 4.35) if letter == "w" else (0,)):
            right = x + (5.4 if letter == "w" else 6.7)
            serif(1+x, 3.3, 1.6)
            stroke(1+x, 3.3, ((x+right)/2+.4, 10), w=1.68)
            stroke((x+right)/2+.4, 10, (right, 3.3))
            serif(right-.54, 3.3, 1.16)
        if letter == "y":
            stroke(4, 9.45, (1.8, 15.62, .36, 12.8))
            dot(.74, 12.4)
    elif letter in "xX":
        y = 3.3 if letter == "x" else 0
        for x in (1.2, 5.9):
            serif(x, y, 1.5)
            serif(x, 10, 1.5)
        stroke(1, y, (6.26, 10), w=bold)
        stroke(6, y, (1, 10))
    elif letter in "zZ":
        y = 3.3 if letter == "z" else 0
        stroke(.7, y+2, (.84, y), (5.72, y))
        stroke(5.6, y, (.7, 10), w=1.75)
        stroke(.36, 10, (5.84, 10), (6, 8))
    elif letter in "sS":
        c.save()
        if letter == "s":
            c.translate(0, 3)
            c.scale(.81, .72)
        stroke(6.7, 2.65, (5.4, -1.3, .9, -.45, .96, 2.42),
               (.96, 5.44, 6.85, 4.99, 6.85, 7.61),
               (6.85, 10.73, 2.3, 11.16, .82, 7.57), w=1.1)
        stroke(1.13, 2.44, (1.04, 5.12, 6.73, 4.51, 6.73, 7.7), w=1.73)
        stroke(6.53, 0, (6.64, 2.45))
        stroke(.93, 7.5, (1.05, 10.12))
        c.restore()
    elif letter == "O":
        bowl(4.06, 5, 3.39, 5.06)
    elif letter in "CQG":
        if letter == "Q":
            bowl(4, 5, 3.22, 5)
            stroke(4, 7.7, (6, 10.6, 8.9, 11.33), w=1.5)
        else:
            stroke(6.72, 2.85, (5.21, -2.6, .97, .22, .97, 5),
                   (.97, 10.4, 5.44, 11.79, 6.94, 8.4), w=1.1)
            c.drawOval(sk.Rect.MakeXYWH(.08, .9, 1.95, 8.19), ink)
            stroke(6.55, 0, (6.72, 2.74))
            if letter == "G":
                serif(6.6, 5.78)
                stroke(6.6, 5.78, (6.6, 9.37), w=bold)
    elif letter in "LFE":
        stem(1.53)
        if letter != "L":
            stroke(1, 0, (6.9, 0), (7.25, 2.1))
            stroke(1.6, 4.9, (5.6, 4.9))
            stroke(5.6, 3.52, (5.6, 6.56))
        if letter != "F":
            stroke(1, 10, (7, 10), (7.5, 7.9))
    elif letter in "NHI":
        stem(1.73)
        if letter != "I":
            stem(6.46)
            if letter == "N":
                stroke(1.8, .1, (6.36, 10), w=1.62)
            else:
                stroke(1.5, 4.89, (6.4, 4.89))
    elif letter in "BPRD":
        stem(1.61)
        for y in ((0, 5) if letter == "B" else (0,)):
            h = 10 if letter == "D" else 5
            a = y + h/2
            stroke(1.4, y, (6, y-.39, 6.82, y+1, 6.82, a),
                   (6.82, y+h-1, 6, y+h+.28, 1.4, y+h))
            c.drawOval(sk.Rect.MakeXYWH(5.71, a-.38*h, 1.64, .76*h), ink)
        if letter == "R":
            stroke(4, 5.12, (6.95, 10), w=bold)
            serif(6.61, 10, 1.42)
    elif letter == "T":
        stem(4)
        stroke(.31, 2.48, (.64, 0), (7.46, 0), (7.78, 2.48))
    elif letter == "A":
        stroke(.85, 10, (4, -.3))
        stroke(4, 0, (7.45, 10), w=bold)
        serif(1.21, r=1.48)
        serif(6.83)
        stroke(2, 6.55, (6, 6.55))
    elif letter == "U":
        serif(1.27, 0)
        serif(6.71, 0)
        stroke(1.37, 0, (1.37, 7.84), w=bold)
        stroke(1.37, 7.32, (1.37, 11, 6.66, 11, 6.66, 7.1), (6.66, 0), w=1.16)
    elif letter == "M":
        stem(1.35)
        stem(8.6)
        stroke(1.35, 0, (5, 10), w=1.48)
        stroke(5, 10, (8.6, 0))
    elif letter in "VW":
        for x in ((0, 4.62) if letter == "W" else (0,)):
            right = x + (6.41 if letter == "W" else 8)
            serif(1+x, 0, 1.61)
            stroke(1+x, 0, ((x+right)/2+.4, 10), w=bold)
            stroke((x+right)/2+.4, 10, (right, 0))
            serif(right-.53, 0, 1.24)
    elif letter == "Y":
        stroke(.67, 0, (4, 5.31), (4, 10), w=bold)
        stroke(4, 5.31, (7.5, 0))
        serif(1.12, 0)
        serif(6.93, 0, 1.32)
        serif(4, 10)
    elif letter == "K":
        stem(1.8)
        stroke(1.79, 6, (7, 0))
        stroke(3.83, 4.15, (7.55, 10), w=bold)
        serif(6.42, 0)
        serif(6.45, 10)
    elif letter == "J":
        serif(4.2, 0)
        stroke(4.2, 0, (4.2, 8), w=bold)
        stroke(4.55, 7.64, (4.16, 10.7, 1.4, 10.68, .81, 8.57))
        dot(.89, 8.42)
    elif letter == "©":
        p.setStrokeWidth(hair)
        c.drawCircle(5.3, 5, 5.16, p)
        stroke(7.49, 3.5, (2, -2.55, 1.9, 12.55, 7.42, 6.52), w=1.07)
    elif letter in ",.:'!":
        if letter != "'":
            dot(1.52, 9.14, 1.07)
        if letter in "':":
            dot(.94, 1.24 if letter == "'" else 4)
        if letter == ",":
            stroke(.58, 12.21, (2.29, 10.51, 2.1, 9.05))
        if letter == "'":
            stroke(1.27, 1, (.63, 3.83), w=1.28)
        if letter == "!":
            stroke(1.53, .28, (1.53, 6.72), w=1.95)
