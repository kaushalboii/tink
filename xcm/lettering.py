"""Rasterize private brush outlines, typeset English, and write timed text.

Each local cue contains start/end frame numbers (end exclusive), zh and en.
An optional paths list holds [fill, x1, y1, x2, y2, ...] contours relative to
the top-left of the 852 x 84 caption band. Missing paths use a local Kai face.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

from .timeline import FPS, H, LENGTH, OUTPUT, W

_CUES = Path("private/cues.json")
_BOX = np.s_[594:678, 214:1066]
_FACES = {
    "zh": ("STXINGKA.TTF", "simkai.ttf", "STKAITI.TTF", "NotoSerifCJK-Regular.ttc"),
    "en": ("georgiab.ttf", "DejaVuSerif-Bold.ttf", "timesbd.ttf"),
    "title": ("constanb.ttf", "georgiab.ttf", "DejaVuSerif-Bold.ttf"),
    "byline": ("georgia.ttf", "DejaVuSerif.ttf", "times.ttf"),
}
_SCALE = 4


@lru_cache(maxsize=1)
def _read_cues() -> list[dict]:
    if not _CUES.is_file():
        raise FileNotFoundError(f"Supply {_CUES} with local start, end, zh and en cues or []")
    cues = json.loads(_CUES.read_text(encoding="utf-8"))
    last = 0
    for cue in cues:
        if not last <= cue["start"] < cue["end"] <= LENGTH:
            raise ValueError("Cues must be ordered, non-overlapping and within the film")
        last = cue["end"]
    return cues


def _cue_index(n: int) -> int | None:
    return next((i for i, cue in enumerate(_read_cues()) if cue["start"] <= n < cue["end"]), None)


def _type(text: str, face: str, size: int, width: int, height: int, tracking=0) -> np.ndarray:
    """Center the visible ink, preserving the vertical room for a shadow."""
    for name in _FACES[face]:
        try:
            font = ImageFont.truetype(name, size * _SCALE)
            break
        except OSError:
            continue
    else:
        raise OSError(f"Please install a local typeface for {face}: {_FACES[face]}")
    runs = list(text) if tracking else [text]
    advance = [font.getlength(run) + tracking * _SCALE for run in runs]
    ink = Image.new("L", (int(sum(advance)) + size * _SCALE * 2, size * _SCALE * 2))
    x = size * _SCALE
    draw = ImageDraw.Draw(ink)
    for run, dx in zip(runs, advance):
        draw.text((x, size * _SCALE), run, font=font, fill=255, anchor="lm")
        x += dx
    box = ink.getbbox()
    if box is None:
        return np.zeros((height, width), np.uint8)
    ink = ink.crop(box)
    factor = min(1 / _SCALE, (width - 20) / ink.width, (height - 12) / ink.height)
    ink = ink.resize((round(ink.width * factor), round(ink.height * factor)), Image.Resampling.LANCZOS)
    canvas = Image.new("L", (width, height))
    canvas.paste(ink, ((width - ink.width) // 2, (height - ink.height) // 2))
    return np.asarray(canvas)


@lru_cache(maxsize=13)
def _glyphs(index: int) -> np.ndarray:
    """Rasterize the fitted outlines in paint order, including inner counters."""
    cue = _read_cues()[index]
    if not cue.get("paths"):
        return _type(cue["zh"], "zh", 66, 852, 84)
    canvas = Image.new("L", (852 * _SCALE, 84 * _SCALE))
    draw = ImageDraw.Draw(canvas)
    for fill, *xy in cue["paths"]:
        p = np.asarray(xy, dtype=np.float32).reshape(-1, 2)
        # Smooth right-angled sampling steps without rounding the brush tips off.
        if len(p) > 8:
            for _ in range(2):
                p = (2 * p + np.roll(p, 1, axis=0) + np.roll(p, -1, axis=0)) * 0.25
        draw.polygon((p * _SCALE).round().astype(int).ravel().tolist(), fill=255 * fill)
    return np.asarray(canvas.resize((852, 84), Image.Resampling.LANCZOS))


@lru_cache(maxsize=13)
def _mask_crop(index: int) -> np.ndarray:
    face = _glyphs(index) > 35
    # Ambient shadow plus an offset penumbra under the strokes.
    d = ndi.distance_transform_edt(~face)
    return ((d < 7.5) | (np.roll(d, (2, 2), (0, 1)) < 8.5)).astype(np.uint8) * 255


def mask(n: int) -> np.ndarray:
    """Return a binary 720p removal matte for a zero-based frame number."""
    matte = np.zeros((H, W), np.uint8)
    index = _cue_index(n)
    if index is not None and n > _read_cues()[index]["start"]:
        matte[_BOX] = _mask_crop(index)
    return matte


def _lit_ink(face: np.ndarray, sigma: float, offset: int, depth: float):
    """Return monochrome premultiplied ink and opacity with a soft charcoal shadow."""
    a = face.astype(np.float32) / 255
    d = ndi.distance_transform_edt(a < 0.5).astype(np.float32)
    shadow = np.exp(-0.5 * np.square(d / sigma)) * depth
    shadow = ndi.gaussian_filter(shadow, 0.85, mode="constant")
    shifted = np.zeros_like(a)
    shifted[offset:, offset:] = shadow[:-offset, :-offset]
    dark = shifted * (1 - a)
    return a * 255 + dark * 7, a + dark


@lru_cache(maxsize=2)
def _lines(index: int):
    zh = _lit_ink(_glyphs(index), 3.5, 2, 0.77)
    en = _lit_ink(_type(_read_cues()[index]["en"], "en", 25, 852, 46), 2.6, 1, 0.98)
    return zh, en


@lru_cache(maxsize=1)
def _credit():
    header = _type("UNOFFICIAL AI ANIMATION STUDY", "title", 21, 560, 36, tracking=2.5)
    byline = _type("Original film and characters © Fantawild Animation", "byline", 18, 560, 36)
    # Keep the ink legible against wandering grey washes without a solid plate.
    ink = np.vstack([header, byline]).astype(np.float32) / 255
    halo = ndi.gaussian_filter(ndi.maximum_filter(ink, 5), 2.2) * (1 - ink) * 0.75
    value = np.where(np.arange(72)[:, None] < 36, 24, 49).astype(np.float32)
    return ink * value + halo * 252, ink + halo


def _blend(region, layer, opacity):
    light, alpha = layer
    result = region * (1 - opacity * alpha[..., None]) + opacity * light[..., None]
    region[:] = np.clip(result + 0.5, 0, 255).astype(np.uint8)


def paint(rgb: np.ndarray, n: int) -> np.ndarray:
    """Draw a bilingual cue or the end credit on a copy of a 720p RGB frame."""
    out = rgb.copy()
    index = _cue_index(n)
    if index is not None:
        cue = _read_cues()[index]
        t = min((n - cue["start"]) / 15, 1.0)
        opacity = t * (2 - t)
        if cue.get("fade_out"):
            opacity *= min(1, (cue["end"] - n) / cue["fade_out"])
        zh, en = _lines(index)
        _blend(out[_BOX], zh, opacity)
        _blend(out[666:712, 214:1066], en, opacity)
    elif 778 <= n < LENGTH:
        t = min((n - 778) / 15, 1.0)
        _blend(out[452:524, 360:920], _credit(), t * t * (3 - 2 * t))
    return out


def _time(frame: int, ass=False) -> str:
    unit = 100 if ass else 1000
    seconds, sub = divmod(round(frame * unit / FPS), unit)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if ass:
        return f"{hours}:{minutes:02}:{seconds:02}.{sub:02}"
    return f"{hours:02}:{minutes:02}:{seconds:02},{sub:03}"


_ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: zh,STXingkai,72,&H00FFFFFF,&H00FFFFFF,&H40000000,&H48000000,0,0,0,0,100,100,1,0,1,2.4,2,5,0,0,0,1
Style: en,Georgia,29,&H00FFFFFF,&H00FFFFFF,&H24000000,&H48000000,-1,0,0,0,100,100,0,0,1,1.5,1,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def build() -> None:
    """Write one bilingual ASS track and a plain SRT for each language."""
    cues = _read_cues()
    OUTPUT.mkdir(exist_ok=True, parents=True)
    ass = [_ASS]
    for language, y in (("zh", 636), ("en", 689)):
        srt = []
        for i, cue in enumerate(cues, start=1):
            a, b, text = cue["start"], cue["end"], cue[language]
            srt.append(f"{i}\n{_time(a)} --> {_time(b)}\n{text}\n\n")
            fade = round(cue.get("fade_out", 0) * 1000 / FPS)
            tags = rf"{{\pos(640,{y})\fad(380,{fade})}}"
            ass.append(f"Dialogue: 0,{_time(a, True)},{_time(b, True)},{language},,0,0,0,,{tags}{text}\n")
        (OUTPUT / f"XCM-Ink.{language}.srt").write_text("".join(srt), encoding="utf-8")
    (OUTPUT / "XCM-Ink.ass").write_text("".join(ass), encoding="utf-8")
