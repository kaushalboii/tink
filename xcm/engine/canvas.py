"""Headless Qt raster canvas for the subset of drawing verbs used by V2.

The artwork uses a path vocabulary shared with the Skia prototypes. Qt's
premultiplied CPU painter handles translucent washes and gradients efficiently
on the production laptop. No display server, font manager or app is needed.
"""
from functools import lru_cache

import numpy as np
from PySide6 import __version__
from PySide6.QtCore import QPointF, QRectF, Qt, QLineF
from PySide6.QtGui import (QBrush, QColor, QImage, QLinearGradient, QPainter,
                           QPainterPath, QPen, QRadialGradient, QTransform)
from . import contour

ColorBLACK, ColorWHITE, ColorTRANSPARENT = 0xff000000, 0xffffffff, 0
kRGBA_8888_ColorType = QImage.Format_RGBA8888
kPremul_AlphaType = QImage.Format_RGBA8888_Premultiplied
kUnpremul_AlphaType = QImage.Format_RGBA8888
kAlpha_8_ColorType = QImage.Format_Alpha8


def ColorSetARGB(a,r,g,b):
    return a << 24 | r << 16 | g << 8 | b


@lru_cache(4096)
def _color(n):
    return QColor.fromRgba(n)


class Path:
    def __init__(self):
        self.value = QPainterPath()
        self.value.setFillRule(Qt.WindingFill)

    def moveTo(self, x,y):
        self.value.moveTo(x,y)
        return self

    def lineTo(self, x,y):
        self.value.lineTo(x,y)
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

    def addCircle(self,x,y,r):
        self.value.addEllipse(QPointF(x,y),r,r)
        return self

    def addPoly(self, points, closed):
        if points:
            self.value.moveTo(*points[0])
            line = self.value.lineTo
            for point in points[1:]:
                line(*point)
            if closed:
                self.close()
        return self

    def addPath(self, other, matrix):
        self.value.addPath(matrix.map(other.value))
        return self


class Matrix(QTransform):
    @staticmethod
    def Translate(x,y):
        m = Matrix()
        m.translate(x,y)
        return m

    preRotate = QTransform.rotate
    preScale = QTransform.scale


class Rect:
    MakeXYWH = QRectF

    @staticmethod
    def MakeLTRB(x,y,r,b):
        return QRectF(x,y,r-x,b-y)

    @staticmethod
    def MakeWH(w,h):
        return QRectF(0,0,w,h)


def _gradient(g, colors, positions):
    if positions is None:
        positions = [i/(len(colors)-1) for i in range(len(colors))]
    for t,c in zip(positions,colors):
        g.setColorAt(t,_color(c))
    return QBrush(g)


class GradientShader:
    @staticmethod
    def MakeLinear(points, colors, positions=None):
        return _gradient(QLinearGradient(*points[0],*points[1]),colors,positions)

    @staticmethod
    def MakeRadial(xy, radius, colors, positions=None):
        return _gradient(QRadialGradient(*xy,radius),colors,positions)


class Paint:
    pressure = False
    kRound_Cap, kRound_Join = Qt.RoundCap, Qt.RoundJoin
    kStroke_Style, kStrokeAndFill_Style = 1, 2

    def __init__(self,Color=ColorBLACK,Alphaf=1.,Style=0,StrokeWidth=1.,
                 StrokeJoin=Qt.MiterJoin,StrokeCap=Qt.FlatCap,AntiAlias=True):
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
        self.opacity = a/255

    def setStyle(self, n):
        self.mode = n

    def setStrokeWidth(self,w):
        self.width = w

    def setStrokeJoin(self,j):
        self.join = j

    def setStrokeCap(self,c):
        self.cap = c

    def pen(self):
        return QPen(self.brush, self.width, Qt.SolidLine, self.cap, self.join)


class Image:
    @staticmethod
    def fromarray(data, *, colorType, alphaType, copy=True):
        h,w = data.shape[:2]
        if colorType == kAlpha_8_ColorType:
            pixels = np.zeros((h,w,4),np.uint8)
            pixels[:,:,3] = data.reshape(h,w)
            data = pixels
        a = np.ascontiguousarray(data)
        return QImage(a.data,w,h,w*4,alphaType).convertToFormat(QImage.Format_ARGB32_Premultiplied)


class Canvas:
    def __init__(self, image):
        self.image = image
        p = self.p = QPainter(image)
        self.level = 0
        p.setRenderHint(QPainter.Antialiasing)
        p.setRenderHint(QPainter.SmoothPixmapTransform)
        self.scale,self.translate,self.rotate = p.scale,p.translate,p.rotate

    def __del__(self):
        if self.p.isActive():
            self.p.end()

    def save(self):
        self.p.save()
        self.level += 1
        return self.level-1

    def restore(self):
        self.p.restore()
        self.level -= 1

    def restoreToCount(self,n):
        while self.level>n:
            self.restore()

    def clear(self,color):
        self.p.save()
        self.p.resetTransform()
        self.p.setCompositionMode(QPainter.CompositionMode_Source)
        self.p.fillRect(self.image.rect(),_color(color))
        self.p.restore()

    def drawColor(self,color):
        self.p.save()
        self.p.resetTransform()
        self.p.fillRect(self.image.rect(),_color(color))
        self.p.restore()

    def drawPaint(self,ink):
        self.p.setOpacity(ink.opacity)
        self.p.fillRect(self.image.rect(),ink.brush)
        self.p.setOpacity(1.)

    def clipPath(self,path,doAntiAlias=True):
        self.p.setClipPath(path.value,Qt.IntersectClip)

    def drawPath(self,path,ink):
        p = self.p
        if ink.opacity!=1:
            p.setOpacity(ink.opacity)
        if ink.mode!=1:
            p.fillPath(path.value,ink.brush)
        if ink.mode and not (ink.pressure and contour.stroke(p, path.value, ink.width, ink.brush)):
            p.strokePath(path.value,ink.pen())
        if ink.opacity!=1:
            p.setOpacity(1.)

    def _apply(self,ink):
        self.p.setOpacity(ink.opacity)
        self.p.setPen(ink.pen() if ink.mode else Qt.NoPen)
        self.p.setBrush(ink.brush if ink.mode!=1 else Qt.NoBrush)

    def drawOval(self,rect,ink):
        if ink.mode == 1 and ink.pressure:
            path = Path()
            path.value.addEllipse(rect)
            return self.drawPath(path, ink)
        self._apply(ink)
        self.p.drawEllipse(rect)
        self.p.setOpacity(1.)

    def drawCircle(self,x,y,r,ink):
        self.drawOval(QRectF(x-r,y-r,2*r,2*r),ink)

    def drawRect(self,rect,ink):
        self._apply(ink)
        self.p.drawRect(rect)
        self.p.setOpacity(1.)

    def drawLine(self,x,y,u,v,ink):
        if ink.pressure and ink.width >= 1:
            return self.drawPath(Path().moveTo(x,y).lineTo(u,v), ink)
        self.p.setPen(ink.pen())
        self.p.drawLine(QLineF(x,y,u,v))

    def drawArc(self,rect,start,span,center,ink):
        self._apply(ink)
        self.p.drawArc(rect,-int(start*16),-int(span*16))
        self.p.setOpacity(1.)

    def drawImageRect(self,img,rect,sampling=None,ink=None):
        self.p.setOpacity(ink.opacity if ink else 1.)
        self.p.drawImage(rect,img)
        self.p.setOpacity(1.)

    def drawImage(self,img,x,y,sampling=None,ink=None):
        self.drawImageRect(img,QRectF(x,y,img.width(),img.height()),sampling,ink)


class Surface:
    def __init__(self,w,h):
        self.image = QImage(w,h,QImage.Format_ARGB32_Premultiplied)
        self.image.fill(0)
        self.c = Canvas(self.image)

    def getCanvas(self):
        return self.c

    def makeImageSnapshot(self):
        return self.image.copy()

    def pixels(self):
        return np.frombuffer(self.image.constBits(),np.uint8).reshape(self.image.height(),-1,4)

    def toarray(self,colorType=kRGBA_8888_ColorType):
        return self.pixels()[:,:,[2,1,0,3]].copy()
