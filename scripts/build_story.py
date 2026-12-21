#!/usr/bin/env python3
"""Build a complete 3D scroll-driven ink cinema website from a story JSON file.

Examples:
    # Rebuild docs/index.html, favicon.svg, and site.webmanifest from story JSON:
    uv run python scripts/build_story.py --story stories/nian-and-sha.json

    # Also regenerate PNG favicons and og-preview.jpg:
    uv run python scripts/build_story.py --story stories/nian-and-sha.json --render-assets

    # Re-render the continuous 30 fps MP4 + synthesized score from xcm/:
    uv run python scripts/build_story.py --story stories/nian-and-sha.json --render-video

    # Full end-to-end rebuild from scratch:
    uv run python scripts/build_story.py --story stories/nian-and-sha.json --all
"""
from __future__ import annotations

import argparse
import html
import json
import subprocess as sp
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

DOCS = ROOT / "docs"
TEMPLATE = ROOT / "templates" / "cinema.html"


def build_ref_cards(story: dict) -> str:
    blocks = []
    for ref in story.get("references", []):
        links_html = "\n            ".join(
            f'<a href="{html.escape(l["href"])}" target="_blank" rel="noopener">{html.escape(l["label"])}</a>'
            for l in ref.get("links", [])
        )
        blocks.append(
            f"""        <div class="ref-card">
          <small>{html.escape(ref["eyebrow"])}</small>
          <strong>{html.escape(ref["title"])}</strong>
          <p>{html.escape(ref["body"])}</p>
          <div class="ref-links">
            {links_html}
          </div>
        </div>"""
        )
    branch = html.escape(story["branch"])
    repo_url = html.escape(story["repoUrl"].rstrip("/"))
    blocks.append(
        f"""        <div class="ref-card">
          <small>{len(blocks) + 1:02d} · Controls &amp; Source</small>
          <strong>Keyboard Shortcuts · <code>{branch}</code></strong>
          <p>Press <strong>F</strong> (or double-click the stage) for edge-to-edge scrollable fullscreen, <strong>Esc</strong> to exit, and <strong>M</strong> to toggle the synthesized orchestral score.</p>
          <div class="ref-links">
            <a href="{repo_url}/tree/{branch}" target="_blank" rel="noopener">Source Branch →</a>
            <a href="{repo_url}/releases" target="_blank" rel="noopener">Releases →</a>
            <a href="?debug=1">Pacing Inspector →</a>
          </div>
        </div>"""
    )
    return "\n\n".join(blocks)


def build_chapter_strip(story: dict) -> str:
    thumbs = [ch for ch in story.get("chapters", []) if ch.get("thumb")]
    if not thumbs:
        return ""
    cards = []
    for idx, ch in enumerate(story["chapters"]):
        if not ch.get("thumb"):
            continue
        mm = int(ch["start"] // 60)
        ss = int(ch["start"] % 60)
        ts = f"{mm:02d}:{ss:02d}"
        cards.append(
            f"""        <button class="ch-card" type="button" data-jump-chapter="{idx}">
          <img src="{html.escape(ch['thumb'])}" alt="{html.escape(ch['id'])} {html.escape(ch['title'])}" loading="lazy" />
          <div class="ch-meta">
            <div class="ch-meta-top"><span>{html.escape(ch['id'])}</span><span>{ts}</span></div>
            <strong>{html.escape(ch['title'])}</strong>
            <span class="zh">{html.escape(ch.get('zh', ''))}</span>
          </div>
        </button>"""
        )
    return '      <div class="chapter-strip">\n' + "\n".join(cards) + "\n      </div>"


def write_web_files(story: dict) -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    tmpl = TEMPLATE.read_text(encoding="utf8")
    p = story["pacing"]
    theme = story.get("theme", {})
    replacements = {
        "__TITLE__": html.escape(story["title"]),
        "__NATIVE_TITLE__": html.escape(story["nativeTitle"]),
        "__SUBTITLE__": html.escape(story["subtitle"]),
        "__SEAL_CHAR__": html.escape(story["sealChar"]),
        "__DESCRIPTION__": html.escape(story["description"]),
        "__POSTER_FRAME__": html.escape(story["posterFrame"]),
        "__VIDEO_FILE__": html.escape(story["videoFile"]),
        "__SCROLL_TRACK_VH__": str(p["scrollTrackVh"]),
        "__FIRST_CHAPTER__": html.escape(f"{story['chapters'][0]['id']} · {story['chapters'][0]['title']}"),
        "__FIRST_CHAPTER_TITLE__": html.escape(story["chapters"][0]["title"]),
        "__CHAPTER_STRIP__": build_chapter_strip(story),
        "__REF_CARDS__": build_ref_cards(story),
        "__CHAPTERS_JSON__": json.dumps(story["chapters"], ensure_ascii=False, indent=6),
        "__PACING_JSON__": json.dumps(p),
        "__DEFAULT_DURATION__": str(story["videoDuration"]),
        "__THEME_BG__": theme.get("bg", "#070609"),
        "__THEME_BG_MID__": theme.get("bgMid", "#1d1824"),
        "__THEME_PAPER__": theme.get("paper", "#fdf8ee"),
        "__THEME_INK__": theme.get("ink", "#161318"),
        "__THEME_ACCENT__": theme.get("accent", "#e6b85c"),
        "__THEME_ACCENT_LIGHT__": theme.get("accentLight", "#f7dc92"),
        "__THEME_ACCENT_RGB__": theme.get("accentRgb", "230, 184, 92"),
        "__THEME_SEAL__": theme.get("seal", "#d94034"),
        "__THEME_SEAL_DARK__": theme.get("sealDark", "#9e221b"),
        "__THEME_PROGRESS_GRAD__": theme.get(
            "progressGradient", "linear-gradient(90deg, #c9332b, #e6b85c, #8c52c9, #6ad0da)"
        ),
    }
    out_html = tmpl
    for key, val in replacements.items():
        out_html = out_html.replace(key, val)
    (DOCS / "index.html").write_text(out_html, encoding="utf8")
    print(f"Wrote {DOCS / 'index.html'}")

    seal_hi = theme.get("seal", "#d94034")
    seal_lo = theme.get("sealDark", "#9e221b")
    bg_col = theme.get("bg", "#070609")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="{html.escape(story['title'])} Seal">
  <defs>
    <linearGradient id="sealGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{seal_hi}" />
      <stop offset="100%" stop-color="{seal_lo}" />
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="60" height="60" rx="12" fill="url(#sealGrad)" />
  <rect x="8" y="8" width="48" height="48" rx="8" fill="none" stroke="#fdf8ee" stroke-opacity="0.72" stroke-width="2" />
  <text x="32" y="42" text-anchor="middle" font-family="Noto Serif Tamil, Tamil Sangam MN, Songti SC, serif" font-size="28" font-weight="700" fill="#fdf8ee">{html.escape(story['sealChar'])}</text>
</svg>
"""
    (DOCS / "favicon.svg").write_text(svg, encoding="utf8")
    manifest = {
        "name": f"{story['title']} ({story['nativeTitle']}) — {story['subtitle']}",
        "short_name": story["shortName"],
        "description": story["description"],
        "start_url": "./",
        "display": "standalone",
        "background_color": bg_col,
        "theme_color": bg_col,
        "icons": [
            {"src": "favicon.svg", "sizes": "any", "type": "image/svg+xml"},
            {"src": "apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    (DOCS / "site.webmanifest").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    print(f"Wrote {DOCS / 'favicon.svg'} and {DOCS / 'site.webmanifest'}")


def render_assets(story: dict) -> None:
    import cv2 as cv
    import numpy as np
    from PySide6.QtCore import QRectF, Qt
    from PySide6.QtGui import QColor, QFont, QGuiApplication, QImage, QLinearGradient, QPainter, QPen

    _app = QGuiApplication.instance() or QGuiApplication(["build_story"])

    def seal(size: int, out_path: Path):
        img = QImage(size, size, QImage.Format_ARGB32_Premultiplied)
        img.fill(Qt.transparent)
        p = QPainter(img)
        p.setRenderHint(QPainter.Antialiasing)
        p.setRenderHint(QPainter.TextAntialiasing)
        pad, r = size * 0.04, size * 0.19
        theme = story.get("theme", {})
        grad = QLinearGradient(0, 0, size, size)
        grad.setColorAt(0.0, QColor(theme.get("seal", "#d94034")))
        grad.setColorAt(1.0, QColor(theme.get("sealDark", "#9e221b")))
        p.setBrush(grad)
        p.setPen(Qt.NoPen)
        p.drawRoundedRect(QRectF(pad, pad, size - 2 * pad, size - 2 * pad), r, r)
        fp = size * 0.12
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor(253, 248, 238, 180), max(1.0, size * 0.03)))
        p.drawRoundedRect(QRectF(fp, fp, size - 2 * fp, size - 2 * fp), r * 0.65, r * 0.65)
        font = QFont()
        for fam in ("Tamil Sangam MN", "Tamil MN", "Songti SC", "PingFang SC", "Hiragino Sans GB", "Serif"):
            font.setFamily(fam)
            if font.exactMatch() or fam == "Serif":
                break
        font.setPixelSize(round(size * (0.44 if len(story["sealChar"]) > 1 else 0.54)))
        font.setBold(True)
        p.setFont(font)
        p.setPen(QColor("#fdf8ee"))
        p.drawText(QRectF(0, -size * 0.02, size, size), Qt.AlignCenter, story["sealChar"])
        p.end()
        img.save(str(out_path))
        print(f"Wrote {out_path}")

    seal(32, DOCS / "favicon-32x32.png")
    seal(180, DOCS / "apple-touch-icon.png")
    seal(512, DOCS / "icon-512.png")

    hero_path = ROOT / story["heroFrame"]
    if not hero_path.is_file():
        print(f"Skipping og-preview.jpg (missing {hero_path}); run with --render-frames first.")
        return
    src = cv.imread(str(hero_path))
    h, w = src.shape[:2]
    canvas = np.full((630, 1200, 3), (10, 9, 13), dtype=np.uint8)
    nh = round(h * (1200 / w))
    resized = cv.resize(src, (1200, nh), interpolation=cv.INTER_AREA)
    y0 = (630 - nh) // 2
    canvas[y0 : y0 + nh, :] = resized
    for y in range(405, 630):
        alpha = ((y - 405) / 225) ** 1.15 * 0.86
        canvas[y] = (canvas[y].astype(np.float32) * (1 - alpha)).astype(np.uint8)
    og = QImage(canvas.data, 1200, 630, 1200 * 3, QImage.Format_BGR888).copy()
    p = QPainter(og)
    p.setRenderHint(QPainter.TextAntialiasing)
    f1 = QFont("Georgia")
    f1.setPixelSize(50)
    f1.setBold(True)
    p.setFont(f1)
    p.setPen(QColor("#fdf8ee"))
    p.drawText(QRectF(56, 502, 1088, 60), Qt.AlignLeft | Qt.AlignVCenter, f"{story['title']}  ·  {story['nativeTitle']}")
    f2 = QFont("Georgia")
    f2.setPixelSize(21)
    p.setFont(f2)
    p.setPen(QColor("#e6b85c"))
    p.drawText(QRectF(56, 562, 1088, 34), Qt.AlignLeft | Qt.AlignVCenter, story["ogSubtitle"])
    p.end()
    og.save(str(DOCS / "og-preview.jpg"), "JPG", 90)
    print(f"Wrote {DOCS / 'og-preview.jpg'}")


def render_frames(story: dict) -> None:
    import cv2 as cv
    from xcm.v2.render import Stage
    from xcm.v2.timeline import unit_at

    out_dir = DOCS / "xcm" / "frames"
    out_dir.mkdir(parents=True, exist_ok=True)
    stage = Stage(final=False)
    frames = story["previewFrames"]
    manifest = []
    t0 = time.monotonic()
    for idx, n in enumerate(frames):
        rgb = stage.frame(n, subtitles=False)
        fn = f"{idx:03d}_{n}.webp"
        cv.imwrite(str(out_dir / fn), cv.cvtColor(rgb, cv.COLOR_RGB2BGR), [cv.IMWRITE_WEBP_QUALITY, 78])
        manifest.append({"index": idx, "frame": n, "unit": unit_at(n), "file": f"xcm/frames/{fn}"})
        if (idx + 1) % 20 == 0 or idx + 1 == len(frames):
            print(f"Frames {idx + 1}/{len(frames)} ({time.monotonic() - t0:.1f}s)", flush=True)
    (out_dir.parent / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")


def render_video(story: dict) -> None:
    from xcm.sound import _write_pcm
    from xcm.v2.music.score import composition
    from xcm.v2.music.studio import Stage as AudioStage
    from xcm.v2.render import Stage as VideoStage
    from xcm.v2.timeline import END, FPS, IN

    out_mp4 = DOCS / story["videoFile"]
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    tmp_wav = ROOT / ".local" / "tmp_score.wav"
    tmp_mp4 = out_mp4.with_suffix(".part.mp4")
    tmp_wav.parent.mkdir(parents=True, exist_ok=True)

    print("Synthesizing orchestral score...", flush=True)
    audio = AudioStage()
    notes = composition()
    for note in notes:
        audio.play(note)
    _write_pcm(tmp_wav, audio.master())
    print(f"Synthesized {len(notes)} notes -> {tmp_wav}", flush=True)

    stage = VideoStage(final=False)
    total = END - IN
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x540", "-framerate", str(FPS),
        "-i", "pipe:0", "-i", str(tmp_wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-pix_fmt", "yuv420p",
        "-g", "15", "-keyint_min", "15", "-sc_threshold", "0", "-bf", "0",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
        str(tmp_mp4),
    ]
    t0 = time.monotonic()
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        try:
            for idx, n in enumerate(range(IN, END), 1):
                proc.stdin.write(memoryview(stage.frame(n, subtitles=False)))
                if idx % 300 == 0 or idx == total:
                    print(f"Video {idx}/{total} ({idx / max(1e-3, time.monotonic() - t0):.1f} fps)", flush=True)
        finally:
            proc.stdin.close()
        if proc.wait():
            raise RuntimeError("FFmpeg encode failed")
    tmp_mp4.replace(out_mp4)
    tmp_wav.unlink(missing_ok=True)
    print(f"Wrote {out_mp4} ({out_mp4.stat().st_size / (1 << 20):.2f} MiB)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--story", type=Path, default=ROOT / "stories" / "nian-and-sha.json")
    parser.add_argument("--render-frames", action="store_true")
    parser.add_argument("--render-video", action="store_true")
    parser.add_argument("--render-assets", action="store_true")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()

    story = json.loads(args.story.read_text(encoding="utf8"))
    if args.all or args.render_frames:
        render_frames(story)
    if args.all or args.render_video:
        render_video(story)
    if args.all or args.render_assets:
        render_assets(story)
    write_web_files(story)


if __name__ == "__main__":
    main()
