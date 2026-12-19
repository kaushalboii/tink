"""Headless Qt raster canvas with optional oblique nib stroke routing."""
from functools import lru_cache
import os

import numpy as np
from PySide6 import __version__
from PySide6.QtCore import QLineF, QPointF, QRectF, Qt
from PySide6.QtGui import (QBrush, QColor, QFont, QFontDatabase, QFontMetricsF,
                           QGuiApplication, QImage, QLinearGradient, QPainter,
                           QPainterPath, QPen, QRadialGradient, QTransform)

from . import contour

# Ensure Qt can shape fonts headlessly without a window server.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

ColorBLACK, ColorWHITE, ColorTRANSPARENT = 0xFF000000, 0xFFFFFFFF, 0


def ColorSetARGB(a, r, g, b):
    return (int(a) << 24) | (int(r) << 16) | (int(g) << 8) | int(b)


@lru_cache(4096)
def _color(n):
    return QColor.fromRgba(int(n))


_APP = None


def ensure_font_engine():
    """Lazily initialize an offscreen QGuiApplication for text shaping."""
    global _APP
    if _APP is None and QGuiApplication.instance() is None:
        _APP = QGuiApplication(["tink"])
    return _APP


@lru_cache(maxsize=8)
def pick_tamil_font():
    ensure_font_engine()
    available = set(QFontDatabase.families())
    for candidate in ("Tamil Sangam MN", "Tamil MN", "Noto Sans Tamil",
                      "Noto Serif Tamil", "Nirmala UI", "Latha"):
        if candidate in available:
            return candidate
    return "Sans Serif"


@lru_cache(maxsize=8)
def pick_latin_font():
    ensure_font_engine()
    available = set(QFontDatabase.families())
    for candidate in ("Georgia", "Palatino", "Baskerville", "Times New Roman",
                      "Optima", "DejaVu Serif", "Serif"):
        if candidate in available:
            return candidate
    return "Serif"


class Path:
    def __init__(self):
        self.value = QPainterPath()
        self.value.setFillRule(Qt.WindingFill)

    def moveTo(self, x, y):
        self.value.moveTo(x, y)
        return self

    def lineTo(self, x, y):
        self.value.lineTo(x, y)
        return self

    def quadTo(self, *args):
        self.value.quadTo(*args)
        return self

    def cubicTo(self, *args):
        self.value.cubicTo(*args)
        return self

    def close(self):
        self.value.closeSubpath()
        return self

    def addCircle(self, x, y, r):
        self.value.addEllipse(QPointF(x, y), r, r)
        return self

    def addPoly(self, points, closed=True):
        if points:
            self.value.moveTo(*points[0])
            line = self.value.lineTo
            for pt in points[1:]:
                line(*pt)
            if closed:
                self.close()
        return self

    def addPath(self, other, matrix=None):
        if matrix is not None:
            self.value.addPath(matrix.map(other.value))
        else:
            self.value.addPath(other.value)
        return self


class Matrix(QTransform):
    @staticmethod
    def Translate(x, y):
        m = Matrix()
        m.translate(x, y)
        return m

    preRotate = QTransform.rotate
    preScale = QTransform.scale


class Rect:
    MakeXYWH = QRectF

    @staticmethod
    def MakeLTRB(x, y, r, b):
        return QRectF(x, y, r - x, b - y)

    @staticmethod
    def MakeWH(w, h):
        return QRectF(0, 0, w, h)


def _gradient(g, colors, positions):
    if positions is None:
        positions = [i / (len(colors) - 1) for i in range(len(colors))]
    for t, c in zip(positions, colors):
        g.setColorAt(float(t), _color(c))
    return QBrush(g)


class GradientShader:
    @staticmethod
    def MakeLinear(points, colors, positions=None):
        return _gradient(QLinearGradient(*points[0], *points[1]), colors, positions)

    @staticmethod
    def MakeRadial(xy, radius, colors, positions=None):
        return _gradient(QRadialGradient(*xy, radius), colors, positions)


class Paint:
    pressure = False
    dry = False
    kRound_Cap, kRound_Join = Qt.RoundCap, Qt.RoundJoin
    kStroke_Style, kStrokeAndFill_Style = 1, 2

    def __init__(self, Color=ColorBLACK, Alphaf=1.0, Style=0, StrokeWidth=1.0,
                 StrokeJoin=Qt.MiterJoin, StrokeCap=Qt.FlatCap, AntiAlias=True):
        self.brush = _color(Color)
        self.opacity = Alphaf
        self.mode = Style
        self.width = StrokeWidth
        self.join = StrokeJoin
        self.cap = StrokeCap

    def setShader(self, brush):
        self.brush = brush

    def setColor(self, n):
        self.brush = _color(n)

    def setAlpha(self, a):
        self.opacity = max(0.0, min(1.0, a / 255.0))

    def setStyle(self, n):
        self.mode = n

    def setStrokeWidth(self, w):
        self.width = w

    def setStrokeJoin(self, j):
        self.join = j

    def setStrokeCap(self, c):
        self.cap = c

    def pen(self):
        return QPen(self.brush, self.width, Qt.SolidLine, self.cap, self.join)


class Canvas:
    def __init__(self, image: QImage):
        self.image = image
        p = self.p = QPainter(image)
        self.level = 0
        p.setRenderHint(QPainter.Antialiasing)
        p.setRenderHint(QPainter.TextAntialiasing)
        p.setRenderHint(QPainter.SmoothPixmapTransform)
        self.scale = p.scale
        self.translate = p.translate
        self.rotate = p.rotate

    def __del__(self):
        if self.p.isActive():
            self.p.end()

    def save(self):
        self.p.save()
        self.level += 1
        return self.level - 1

    def restore(self):
        self.p.restore()
        self.level -= 1

    def restoreToCount(self, n):
        while self.level > n:
            self.restore()

    def clear(self, color):
        self.p.save()
        self.p.resetTransform()
        self.p.setCompositionMode(QPainter.CompositionMode_Source)
        self.p.fillRect(self.image.rect(), _color(color))
        self.p.restore()

    def drawColor(self, color):
        self.p.save()
        self.p.resetTransform()
        self.p.fillRect(self.image.rect(), _color(color))
        self.p.restore()

    def drawPaint(self, ink):
        self.p.setOpacity(ink.opacity)
        self.p.fillRect(self.image.rect(), ink.brush)
        self.p.setOpacity(1.0)

    def clipPath(self, path):
        self.p.setClipPath(path.value, Qt.IntersectClip)

    def drawPath(self, path, ink):
        p = self.p
        if ink.opacity != 1.0:
            p.setOpacity(ink.opacity)
        if ink.mode != 1:
            p.fillPath(path.value, ink.brush)
        if ink.mode and not (
            ink.pressure and contour.stroke(p, path.value, ink.width, ink.brush, dry=ink.dry)
        ):
            p.strokePath(path.value, ink.pen())
        if ink.opacity != 1.0:
            p.setOpacity(1.0)

    def _apply(self, ink):
        self.p.setOpacity(ink.opacity)
        self.p.setPen(ink.pen() if ink.mode else Qt.NoPen)
        self.p.setBrush(ink.brush if ink.mode != 1 else Qt.NoBrush)

    def drawOval(self, rect, ink):
        if ink.mode == 1 and ink.pressure:
            path = Path()
            path.value.addEllipse(rect)
            return self.drawPath(path, ink)
        self._apply(ink)
        self.p.drawEllipse(rect)
        self.p.setOpacity(1.0)

    def drawCircle(self, x, y, r, ink):
        self.drawOval(QRectF(x - r, y - r, 2 * r, 2 * r), ink)

    def drawRect(self, rect, ink):
        self._apply(ink)
        self.p.drawRect(rect)
        self.p.setOpacity(1.0)

    def drawLine(self, x, y, u, v, ink):
        if ink.pressure and ink.width >= 1:
            return self.drawPath(Path().moveTo(x, y).lineTo(u, v), ink)
        self.p.setOpacity(ink.opacity)
        self.p.setPen(ink.pen())
        self.p.drawLine(QLineF(x, y, u, v))
        self.p.setOpacity(1.0)

    def drawTextCentered(self, text, x, y, font_family, size, color_argb,
                         alpha=1.0, weight=QFont.Normal, tracking=0.0,
                         shadow_argb=0xB8120C0A, shadow_offset=1.8):
        ensure_font_engine()
        font = QFont(font_family)
        font.setPointSizeF(size)
        if weight != QFont.Normal:
            font.setWeight(weight)
        if tracking:
            font.setLetterSpacing(QFont.AbsoluteSpacing, tracking)
        metrics = QFontMetricsF(font)
        w = metrics.horizontalAdvance(text)
        ascent = metrics.ascent()
        p = self.p
        p.save()
        p.setFont(font)
        draw_x = x - w / 2.0
        draw_y = y + ascent * 0.35
        if shadow_argb:
            p.setOpacity(alpha * 0.72)
            p.setPen(_color(shadow_argb))
            for ox, oy in ((0, shadow_offset), (shadow_offset * 0.5, shadow_offset * 0.7),
                           (-shadow_offset * 0.5, shadow_offset * 0.7)):
                p.drawText(QPointF(draw_x + ox, draw_y + oy), text)
        p.setOpacity(alpha)
        p.setPen(_color(color_argb))
        p.drawText(QPointF(draw_x, draw_y), text)
        p.restore()

    def drawImageRect(self, img, rect, alpha=1.0):
        self.p.setOpacity(alpha)
        self.p.drawImage(rect, img)
        self.p.setOpacity(1.0)


class Surface:
    def __init__(self, w, h):
        self.image = QImage(w, h, QImage.Format_ARGB32_Premultiplied)
        self.image.fill(0)
        self.c = Canvas(self.image)

    def getCanvas(self):
        return self.c

    def makeImageSnapshot(self):
        return self.image.copy()

    def pixels(self):
        return np.frombuffer(self.image.constBits(), np.uint8).reshape(self.image.height(), -1, 4)
