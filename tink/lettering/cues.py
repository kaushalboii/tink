"""Bilingual Tamil / English Sangam cues, burn-in renderer, and SRT/VTT/ASS exporters."""
from dataclasses import dataclass
from pathlib import Path

from tink.engine import canvas as sk
from tink.engine.brush import phase
from tink.timeline import BASENAME, FPS


@dataclass(frozen=True)
class Cue:
    start: int
    end: int
    title_ta: str
    title_en: str
    ta: str
    en: str


CUES = (
    Cue(
        175, 340,
        "நெய்தல்", "NEYDAL · COAST",
        "அலைகடல் ஓயாது; மாலை வெயில் சாய்கிறது",
        "The shore keeps its watch as the vermilion sun folds into the sea",
    ),
    Cue(
        385, 550,
        "குறிஞ்சி", "KURINJI · HILLS",
        "பன்னீராண்டு ஒருமுறை மலரும் நீலக்குறிஞ்சி",
        "High in the Western Ghats, blue kurinji blooms once in twelve rains",
    ),
    Cue(
        595, 760,
        "மருதம்", "MARUDAM · PLAINS",
        "வயல்வெளி விடியல்; தாமரைக் குளத்தில் நாரை",
        "At dawn across the rice plains, a lone crane wakes the lotus pond",
    ),
    Cue(
        805, 970,
        "முல்லை", "MULLAI · FOREST",
        "கார்மேகம் சூழ்கிறது; தோகை விரித்து மயில் ஆடும்",
        "Monsoon clouds gather dark, and the peacock opens its storm of eyes",
    ),
    Cue(
        1015, 1180,
        "பாலை", "PALAI · ARID",
        "வெயில் கொளுத்தும் பாலை; காற்றோடு அலையும் நிழல்",
        "Noon wind sweeps the ochre ridge, dry brush leaving only light and dust",
    ),
)


def caption(c, n: int) -> None:
    """Render delicate bilingual caption & tiny tinai chapter tag."""
    for cue in CUES:
        if cue.start <= n < cue.end:
            fade_in = phase(n, cue.start, cue.start + 18)
            fade_out = 1.0 - phase(n, cue.end - 18, cue.end)
            a = min(fade_in, fade_out)
            if a <= 0.01:
                return
            # Top-left minimal chapter badge
            c.drawTextCentered(
                f"{cue.title_ta}  ·  {cue.title_en}",
                138, 38, sk.pick_tamil_font(), 10.5,
                0xFFF6ECDA, alpha=a * 0.88, shadow_argb=0xB0100C0A, shadow_offset=1.4,
            )
            # Bottom bilingual caption (crisp warm ivory over dark soft shadow)
            c.drawTextCentered(
                cue.ta, 640, 482, sk.pick_tamil_font(), 16.5,
                0xFFFFF8EC, alpha=a * 0.96, shadow_argb=0xD80E0907, shadow_offset=1.9,
            )
            c.drawTextCentered(
                cue.en, 640, 509, sk.pick_latin_font(), 10.8,
                0xFFF2E2C4, alpha=a * 0.90, tracking=0.8, shadow_argb=0xD00E0907, shadow_offset=1.5,
            )
            return


def _ts(frame: int, sep: str = ",") -> str:
    ms = round(frame * 1000 / FPS)
    hh, ms = divmod(ms, 3_600_000)
    mm, ms = divmod(ms, 60_000)
    ss, ms = divmod(ms, 1000)
    return f"{hh:02d}:{mm:02d}:{ss:02d}{sep}{ms:03d}"


def _ts_ass(frame: int) -> str:
    cs = round(frame * 100 / FPS)
    hh, cs = divmod(cs, 360_000)
    mm, cs = divmod(cs, 6_000)
    ss, cs = divmod(cs, 100)
    return f"{hh}:{mm:02d}:{ss:02d}.{cs:02d}"


def export_subtitles(out_dir: Path, stem: str = BASENAME) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []

    for lang, attr in (("ta", "ta"), ("en", "en")):
        srt_lines = []
        vtt_lines = ["WEBVTT", ""]
        for i, cue in enumerate(CUES, 1):
            text = getattr(cue, attr)
            srt_lines.append(f"{i}\n{_ts(cue.start, ',')} --> {_ts(cue.end, ',')}\n{text}\n")
            vtt_lines.append(f"{i}\n{_ts(cue.start, '.')} --> {_ts(cue.end, '.')}\n{text}\n")
        srt_path = out_dir / f"{stem}.{lang}.srt"
        vtt_path = out_dir / f"{stem}.{lang}.vtt"
        srt_path.write_text("\n".join(srt_lines), encoding="utf8")
        vtt_path.write_text("\n".join(vtt_lines), encoding="utf8")
        written.extend((srt_path, vtt_path))

    ass_header = """[Script Info]
Title: Tink - Aintinai (v1)
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 540

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Tamil,Tamil Sangam MN,22,&H00ECF8FF,&H00FFFFFF,&H000A090E,&H96000000,0,0,0,0,100,100,0,0,1,1.6,1.2,2,40,40,40,1
Style: English,Georgia,14,&H00C4E2F2,&H00FFFFFF,&H000A090E,&H96000000,0,0,0,0,100,100,0.6,0,1,1.2,1.0,2,40,40,16,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ass_events = []
    for cue in CUES:
        st, en = _ts_ass(cue.start), _ts_ass(cue.end)
        ass_events.append(f"Dialogue: 0,{st},{en},Tamil,,0,0,0,,{{\\fad(450,450)}}{cue.ta}")
        ass_events.append(f"Dialogue: 0,{st},{en},English,,0,0,0,,{{\\fad(450,450)}}{cue.en}")
    ass_path = out_dir / f"{stem}.ass"
    ass_path.write_text(ass_header + "\n".join(ass_events) + "\n", encoding="utf8")
    written.append(ass_path)
    return written
