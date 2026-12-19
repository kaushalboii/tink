"""Compare two locked timelines and publish a private, standalone proof sheet."""
from __future__ import annotations

import csv
import json
import math
import subprocess
from fractions import Fraction
from html import escape
from itertools import zip_longest
from pathlib import Path

import av
import cv2 as cv
import numpy as np

from .timeline import CUTS, FPS, H, LENGTH, OUTPUT, ROOT, UNITS, W, Meter, init_cpu, save

REPORT = ROOT / "report"
SAMPLES = (30, 75, 115, 130, 175, 195, 230, 270, 350, 410, 448,
           478, 515, 572, 612, 658, 745, 815)
LUMA = np.clip(np.rint((np.arange(256) - 16) * 255 / 219), 0, 255).astype("uint8")


def _ssim(a, b):
    """Wang et al. SSIM on full-range luma with valid 11x11 windows."""
    def blur(x):
        return cv.GaussianBlur(x, (11, 11), 1.5)[5:-5, 5:-5]

    x, y = a.astype("float32"), b.astype("float32")
    mx, my = blur(x), blur(y)
    xx, yy, xy = mx * mx, my * my, mx * my
    cov = blur(x * y) - xy
    variance = (blur(x * x) - xx) + (blur(y * y) - yy)
    score = ((2 * xy + 6.5025) / (xx + yy + 6.5025)
             * ((2 * cov + 58.5225) / (variance + 58.5225)))
    return cv.mean(score)[0]


def _edges(a, b):
    """Symmetric clipped chamfer distance, in original 720p pixels."""
    def directed(mask, target):
        distance = cv.distanceTransform(255 - target, cv.DIST_L2, 3)
        return cv.mean(np.minimum(distance, 6), mask=mask)[0] * 2

    x, y = cv.Canny(a, 45, 100), cv.Canny(b, 45, 100)
    if not cv.countNonZero(x) or not cv.countNonZero(y):
        return 12.0 if cv.countNonZero(x) or cv.countNonZero(y) else 0.0
    return (directed(x, y) + directed(y, x)) / 2


def _movement(a, b, last):
    if last is None:
        return 0., 0., 0.
    change = cv.absdiff(a, last[0][:len(a)])
    rebuilt = cv.absdiff(b, last[1][:len(b)])
    # Excess variation in pixels with <=2 levels of movement in the reference.
    still = cv.compare(change, 2, cv.CMP_LE)
    flicker = cv.mean(cv.subtract(rebuilt, change), mask=still)[0]
    return cv.mean(change)[0], cv.mean(rebuilt)[0], flicker


def _track(a, b, last, change):
    """Subpixel correspondence and motion error. Unmatched features get no score."""
    result = dict(corners=0, matches=0, tracked=0, feature_px=None, motion_px=None)
    points = cv.goodFeaturesToTrack(a, 80, .025, 10)
    if points is None:
        return result

    def follow(start, end, xy):
        positions, status, _ = cv.calcOpticalFlowPyrLK(
            start, end, xy, None, winSize=(15, 15), maxLevel=2,
            criteria=(cv.TERM_CRITERIA_EPS | cv.TERM_CRITERIA_COUNT, 12, .03))
        x, y = positions.reshape(-1, 2).T
        inside = (x >= 0) & (x < end.shape[1]) & (y >= 0) & (y < len(end))
        return positions, (status.reshape(-1) == 1) & inside

    def pixels(delta):
        return np.linalg.norm(delta.reshape(-1, 2), axis=1) * 2

    matched, ok = follow(a, b, points)
    returned, reverse = follow(b, a, matched)
    # Check round-trip consistency. Report coverage so a failed match cannot
    # appear as perfect agreement in low-texture or badly mismatched scenes.
    good = ok & reverse & (pixels(points - returned) <= 2)
    result.update(corners=len(points), matches=int(good.sum()))
    if not good.any():
        return result
    result["feature_px"] = round(float(np.median(pixels(points - matched)[good])), 4)
    if last is None or change >= 32:
        return result
    left, valid_left = follow(a, last[0][:len(a)], points)
    right, valid_right = follow(b, last[1][:len(b)], matched)
    reliable = good & valid_left & valid_right
    result["tracked"] = int(reliable.sum())
    if reliable.any():
        drift = pixels((left - points) - (right - matched))
        result["motion_px"] = round(float(np.median(drift[reliable])), 4)
    return result


def _palette(a, b):
    """Earth mover distance between two one-channel histograms, in code values."""
    def hist(x):
        return cv.calcHist([x], [0], None, [256], [0, 256])

    return float(np.abs(np.cumsum(hist(a) - hist(b))).sum()) / a.size


def _planes(frame, height):
    # Read the native Rec.709 planes, avoiding accidental RGB matrix changes.
    packed = frame.to_ndarray(format="yuv420p")
    y = cv.resize(packed[:height], (W // 2, height // 2), interpolation=cv.INTER_AREA)
    u, v = packed[H:].reshape(2, H // 2, W // 2)
    return cv.LUT(y, LUMA), u[:height // 2], v[:height // 2]


def _timing(rows, tiny):
    """Match source high-change landmarks against the nearby output sequence."""
    motion = [row["reference_motion"] for row in rows]
    events = []
    for n in range(4, len(rows) - 4):
        if motion[n] < 32 or motion[n] < max(motion[n-4:n+5]):
            continue
        if events and n - events[-1]["frame"] <= 4:
            continue

        def cost(offset):
            return sum(cv.norm(tiny[i][0], tiny[i+offset][1], cv.NORM_L1)
                       for i in range(n-1, n+2))

        lag = min(range(-3, 4), key=lambda d: (cost(d), abs(d)))
        events.append({"frame": n, "seconds": round(n / FPS, 4),
                       "match": n + lag, "lag_frames": lag})
    return events


def _save_pair(folder, n, source, movie):
    """Keep a small proof set on disk, including the unmasked lettering."""
    a, b = [f.to_ndarray(format="bgr24", src_colorspace="ITU709") for f in (source, movie)]
    error = cv.absdiff(a, b).max(axis=2)
    heat = cv.applyColorMap(cv.convertScaleAbs(error, alpha=4.), cv.COLORMAP_INFERNO)
    for name, img in (("source", a), ("render", b), ("error", heat)):
        path = folder / f"{n}-{name}.jpg"
        if not cv.imwrite(str(path), img, [cv.IMWRITE_JPEG_QUALITY, 95]):
            raise OSError(f"Unable to write {path}")


def _scan(source, movie, folder):
    rows, tiny, samples = [], [], set(SAMPLES)
    last = worst = None
    meter = Meter("proof")
    with av.open(str(source)) as original, av.open(str(movie)) as rendered:
        for container in (original, rendered):
            stream = container.streams.video[0]
            if (stream.width, stream.height, stream.average_rate) != (W, H, FPS):
                raise ValueError("Both clips must be 1280x720 at 30 fps")
            stream.codec_context.thread_count = 2
        pairs = zip_longest(original.decode(video=0), rendered.decode(video=0))
        for n, (ref, dst) in enumerate(pairs):
            if n >= LENGTH or ref is None or dst is None:
                raise ValueError(f"Unexpected or missing frame at {n}")
            if any(f.time is None or abs(f.time - n / FPS) > .002 for f in (ref, dst)):
                raise ValueError(f"Incorrect presentation time at frame {n}")
            unit = next(name for name, (start, end) in UNITS.items() if start <= n < end)
            height = 448 if n >= CUTS[-2] else 560
            a, u, v = _planes(ref, height)
            b, uu, vv = _planes(dst, height)
            m0, m1, shimmer = _movement(a, b, last)
            geometry = _track(a, b, last, m0)
            last = (a, b)
            tiny.append(tuple(cv.resize(im[:224], (80, 28), interpolation=cv.INTER_AREA)
                              for im in last))
            score = _ssim(a, b)
            rows.append(dict(shot=unit, frame=n, seconds=round(n / FPS, 5),
                             ssim=round(score, 6), edge_px=round(_edges(a, b), 4),
                             luma_mae=round(cv.mean(cv.absdiff(a, b))[0], 4),
                             chroma_mae=round((cv.mean(cv.absdiff(u, uu))[0] +
                                               cv.mean(cv.absdiff(v, vv))[0]) / 2, 4),
                             palette=round((_palette(u, uu) + _palette(v, vv)) / 2, 4),
                             reference_motion=round(m0, 4), render_motion=round(m1, 4),
                             flicker=round(shimmer, 4), **geometry))
            if n in samples:
                _save_pair(folder, n, ref, dst)
            if worst is None or score < worst[0]:
                worst = (score, n, ref, dst)
            if n + 1 in CUTS:
                if worst[1] not in samples:
                    _save_pair(folder, *worst[1:])
                    samples.add(worst[1])
                worst = None
                meter.log(n+1, LENGTH)
    if len(rows) != LENGTH:
        raise ValueError(f"Expected {LENGTH} frames in each clip, found {len(rows)}")
    return rows, _timing(rows, tiny), sorted(samples)


def _summarize(rows):
    fields = ("ssim", "edge_px", "luma_mae", "chroma_mae", "palette", "flicker",
              "feature_px", "motion_px")
    means = {}
    for key in fields:
        values = [r[key] for r in rows if r[key] is not None]
        means[key] = round(sum(values) / len(values), 5) if values else None
    counts = {k: sum(r[k] for r in rows) for k in ("corners", "matches", "tracked")}
    worst = min(rows, key=lambda row: row["ssim"])
    return dict(first=rows[0]["frame"], last=rows[-1]["frame"], frames=len(rows),
                **means, **counts, worst=worst["frame"], min_ssim=worst["ssim"])


def _levels(file):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-threads", "1", "-i", str(file),
         "-map", "0:a:0", "-af", "loudnorm=I=-16:TP=-1:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, check=True,
        encoding="utf8", errors="replace")
    measured = json.loads(result.stderr[result.stderr.rfind("{"):result.stderr.rfind("}")+1])
    return float(measured["input_i"]), float(measured["input_tp"])


def _inspect(file):
    is_wav, is_master = file.suffix == ".wav", file.suffix == ".mkv"
    cmd = ["ffprobe", "-v", "error", "-threads", "2", "-of", "json",
           "-show_streams", "-show_format"]
    if is_master:
        # MP4 counts are already checked by paired, timestamp-aware decoding.
        cmd.extend(["-count_frames", "-show_frames", "-show_entries", "frame=media_type,nb_samples"])
    probe = json.loads(subprocess.check_output([*cmd, str(file)]))
    streams = {stream["codec_type"]: stream for stream in probe["streams"]}
    audio = streams["audio"]
    info = {"file": file.name, "audio": audio["codec_name"],
            "channels": audio["channels"], "rate": int(audio["sample_rate"])}
    problems = []
    if (info["channels"], info["rate"]) != (2, 48000):
        problems.append("Expected stereo at 48 kHz")
    if is_wav or is_master:
        if not info["audio"].startswith("pcm_"):
            problems.append("Expected PCM")
    elif info["audio"] != "aac":
        problems.append("Expected AAC")
    if is_wav:
        samples = int(audio["duration_ts"]) * Fraction(audio["time_base"]) * info["rate"]
        info["samples"] = int(samples)
        if samples != 48000 * LENGTH // FPS:
            problems.append("Wrong sample count")
    else:
        v = streams["video"]
        if abs(float(audio.get("start_time", 0))) > .002:
            problems.append("Audio start differs by over 2 ms")
        if is_master:
            info["samples"] = sum(f["nb_samples"] for f in probe["frames"]
                                  if f["media_type"] == "audio")
            if info["samples"] != 48000 * LENGTH // FPS:
                problems.append("Wrong master PCM sample count")
        elif abs(float(audio["duration"]) - LENGTH / FPS) > .002:
            problems.append("AAC timeline differs by over 2 ms")
        info.update(video=v["codec_name"], width=v["width"], height=v["height"],
                    fps=v["avg_frame_rate"], duration=float(probe["format"]["duration"]),
                    frames=int(v["nb_read_frames"] if is_master else v.get("nb_frames", LENGTH)))
        if (info["width"], info["height"], Fraction(info["fps"]), info["frames"]) != (W, H, FPS, LENGTH):
            problems.append("Unexpected frame size, rate or count")
        if abs(info["duration"] - LENGTH / FPS) > .002:
            problems.append("Duration differs by over 2 ms")
        if info["video"] != ("ffv1" if is_master else "h264"):
            problems.append("Unexpected video codec")
        if not is_master:
            for key in ("color_space", "color_primaries", "color_transfer"):
                if v.get(key) != "bt709":
                    problems.append(f"Expected BT.709 for {key}")
            if v["pix_fmt"] != "yuv420p":
                problems.append("Expected 8-bit 4:2:0")
    if not is_master:
        info["lufs"], info["dbtp"] = _levels(file)
        if not math.isfinite(info["dbtp"]) or info["dbtp"] > -1:
            problems.append("Silent audio or true peak exceeds -1 dBTP")
        for metric in ("lufs", "dbtp"):
            if not math.isfinite(info[metric]):
                info[metric] = None
    return dict(**info, problems=problems)


def _csv(path, rows, default=()):
    with path.open("w", encoding="utf8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]) if rows else default)
        writer.writeheader()
        writer.writerows(rows)


def compare(source: Path):
    """Validate the release and save comparison data locally. Fail on bad media."""
    init_cpu()
    REPORT.mkdir(parents=True, exist_ok=True)
    video = OUTPUT / "XCM-Ink.mp4"
    rows, timing, samples = _scan(source, video, REPORT)
    shots = [dict(shot=name, **_summarize(rows[a:b])) for name, (a, b) in UNITS.items()]
    _csv(REPORT / "frames.csv", rows)
    _csv(REPORT / "shots.csv", shots)
    _csv(REPORT / "timing.csv", timing, ("frame", "seconds", "match", "lag_frames"))
    checks = [_inspect(p) for p in (video, OUTPUT / "XCM-Ink-Soundtrack.wav",
                                    OUTPUT / "XCM-Ink-Master.mkv")]
    summary = dict(overall=_summarize(rows), shots=shots, checked=checks, landmarks=timing)
    save(REPORT / "summary.json", summary)
    _page(REPORT / "index.html", summary, rows, samples)
    print(summary["overall"], REPORT / "index.html", flush=True)
    errors = [f"{check['file']} / {issue}" for check in checks for issue in check["problems"]]
    if errors:
        raise ValueError("\n".join(errors))
    return summary


def _page(path, summary, rows, samples):
    """A local light table. No server, CDN or access to the source file required."""
    def fmt(number):
        return "—" if number is None else f"{number:.2f}"

    overall = summary["overall"]
    timing = summary["landmarks"]
    matches = sum(abs(r["lag_frames"]) <= 1 for r in timing)
    peaks = f"{matches} / {len(timing)}" if timing else "—"
    table = "".join(
        f'<tr><th><button data-n="{r["worst"]}">{r["shot"]} ↗</button></th>'
        f'<td>{r["first"]}–{r["last"]}</td><td>{r["ssim"]:.4f}</td>'
        f'<td>{r["edge_px"]:.2f}</td><td>{r["luma_mae"]:.2f}</td>'
        f'<td>{r["chroma_mae"]:.2f}</td><td>{r["palette"]:.2f}</td>'
        f'<td>{fmt(r["feature_px"])}</td><td>{fmt(r["motion_px"])}</td>'
        f'<td>{r["flicker"]:.2f}</td>'
        f'<td>{r["worst"]} · {r["min_ssim"]:.4f}</td></tr>'
        for r in summary["shots"])
    checks = ""
    for item in summary["checked"]:
        details = [item["audio"], f'{item["rate"]:,} Hz', f'{item["channels"]} ch']
        if "video" in item:
            details[:0] = [item["video"], f'{item["width"]} × {item["height"]}',
                           f'{item["frames"]} frames', f'{item["duration"]:.3f} s']
        if "samples" in item:
            details.append(f'{item["samples"]:,} samples / ch')
        if item.get("dbtp") is not None:
            details.append(f'{item["dbtp"]} dBTP')
        status = " · ".join(item["problems"]) or "Verified"
        checks += (f'<p><strong>{escape(item["file"])}</strong> · {escape(status)}<br>'
                   + escape(" · ".join(details)) + "</p>")
    options = "".join(
        f'<option value="{n}">{rows[n]["shot"]} · {n:03} · {n / FPS:.2f} s</option>'
        for n in samples)
    scores = json.dumps({n: rows[n] for n in samples})
    points = " ".join(f'{n},{100*(1-row["ssim"]):.2f}' for n, row in enumerate(rows))
    bottom = max(5, math.ceil(100 * (1 - overall["min_ssim"])))
    path.write_text(f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ink study · Motion proofs</title>
<style>
*{{box-sizing:border-box}} body{{background:#f7f5ef;color:#1f2625;font:16px/1.55 system-ui,sans-serif;
max-width:1320px;padding:3vw;margin:auto}} a,button,strong{{color:#96392a}} nav,.controls,.stats{{display:flex;
flex-wrap:wrap;align-items:center;gap:1rem}} nav{{border-bottom:1px solid;padding-bottom:12px;font-size:14px}}
nav b{{margin-right:auto;letter-spacing:.15em}} h1,h2,em{{font:normal clamp(32px,5vw,64px)/1.1 Georgia,serif;
letter-spacing:-.04em;margin:32px 0 16px}} h2,em{{font-size:32px}} em{{display:block;margin:0 0 4px}}
.stats>div{{flex:auto;color:#565955;font-size:14px}} .stats em{{color:#1f2625}} .controls{{margin:1em 0;gap:.5rem}}
button,select{{padding:.5em .9em;font:inherit;border:1px solid #cac7bd;background:none;cursor:pointer}}
button:hover,button[aria-pressed=true]{{color:white;background:#91382a}} input{{accent-color:#91382a}}
#proof{{display:grid;gap:.4rem;grid-template-columns:1fr 1fr;position:relative;background:#161817;overflow:hidden}}
#proof div{{overflow:hidden}} img{{width:100%;display:block}} #proof.overlay{{display:block}}
#proof.overlay div+div{{position:absolute;inset:0}} #proof.zoom img{{transform:scale(2.4);transform-origin:var(--xy,50% 50%)}}
svg{{display:block;width:100%;height:90px;background:#eeece3;margin-top:24px}}
table{{border-collapse:collapse;min-width:980px;width:100%;text-align:right;font-variant-numeric:tabular-nums}}
td,th{{border-bottom:1px solid #d3d1c9;padding:9px}} th:first-child{{text-align:left}}
p,output{{color:#555b58;max-width:88ch}} output{{display:block;margin:.6em 0}}
@media(max-width:650px){{#proof{{grid-template-columns:1fr}}}}
</style>
<nav><b>XCM INK / PRIVATE PROOF</b>
<a href="frames.csv">Frames</a><a href="shots.csv">Shots</a><a href="timing.csv">Timings</a>
<a href="summary.json">Diagnostics</a></nav>
<h1>Ink in motion</h1>
<div class="stats"><div><em>{overall["frames"]}</em>Frame pairs</div>
<div><em>{overall["ssim"]:.4f}</em>Mean luma SSIM</div>
<div><em>{overall["edge_px"]:.2f} px</em>Mean edge distance</div>
<div><em>{peaks}</em>Motion landmarks within one frame</div></div>
<svg viewBox="0 0 {len(rows)-1} {bottom}" preserveAspectRatio="none" role="img"
aria-label="SSIM over time, top is 1.0"><polyline fill="none" vector-effect="non-scaling-stroke"
stroke="#96392a" stroke-width="1.4" points="{points}"/>
<line id="cursor" y2="{bottom}" vector-effect="non-scaling-stroke" stroke="black"/></svg>
<small>SSIM by frame · 1.0 at top · lowest {overall["min_ssim"]:.4f} at frame {overall["worst"]}</small>
<section id="inspect">
<div class="controls"><select aria-label="Proof frame" id="frame">{options}</select>
<button data-mode="pair">Side by side</button><button data-mode="overlay">Overlay</button>
<button data-mode="heat">Heat map</button><button id="zoom">Detail</button>
<input type="range" min="0" max="100" value="50" aria-label="Render opacity" hidden></div>
<output></output>
<div id="proof"><div><img alt="Reference"></div><div><img alt="Reconstruction or error"></div></div>
<p>Reference first. The heat map amplifies the largest absolute channel difference by four,
including intentional text changes. Select Detail and move across either view to inspect the same area in both.</p>
</section>
<h2>Shot notes</h2>
<p>Choose a shot to inspect its lowest scoring frame.</p>
<div style="overflow:auto"><table><thead><tr><th>Shot</th><th>Frames</th><th>SSIM</th><th>Edge px</th>
<th>Y error</th><th>UV error</th><th>Palette</th><th>Point px</th><th>Motion px</th>
<th>Flicker</th><th>Low frame · SSIM</th></tr></thead>
<tbody>{table}</tbody></table></div>
<h2>Delivery checks</h2>{checks}
<h2>Reading the numbers</h2>
<p>Scores use the top 560 source rows and the top 448 on the closing card, excluding captions
and revised credits. The images above show the full frames. SSIM uses half-size full-range luma
and 11 × 11 Gaussian windows. Y and UV are mean absolute errors in expanded luma and native
chroma levels. Palette measures the mean distance between chroma histograms in code values.
Edge distance averages symmetric Canny contour distances, capped at 12 source pixels.</p>
<p>Point and motion distances average each frame’s median spatial and interframe displacement
errors on matched corners. Pyramidal Lucas–Kanade tracking accepted {overall["matches"]:,} of
{overall["corners"]:,} corners after round-trip checks. {overall["tracked"]:,} provided motion
estimates outside high-change frames. Frames without matches have no score for that measure.</p>
<p>Flicker measures added absolute temporal change on reference pixels changing by at most two levels.
Motion landmarks are reference change peaks of at least 32 levels. Each matches a three-frame
sequence within ±3 frames using the upper 448 rows. This measures edit alignment, not semantic similarity.
Frame numbers start at zero. Proof images are private and should stay out of public builds.</p>
<script>
const scores={scores}, sel=document.querySelector('#frame'), proof=document.querySelector('#proof'),
      [a,b]=proof.querySelectorAll('img'), range=document.querySelector('input');
let mode='pair';
function show(){{
  const n=sel.value, v=scores[n], mix=mode==='overlay', line=document.querySelector('#cursor');
  line.setAttribute('x1',n); line.setAttribute('x2',n);
  a.src=n+'-source.jpg'; b.src=n+(mode==='heat'?'-error.jpg':'-render.jpg');
  proof.classList.toggle('overlay',mix); range.hidden=!mix; b.style.opacity=mix?range.value/100:1;
  document.querySelectorAll('[data-mode]').forEach(el=>el.setAttribute('aria-pressed',el.dataset.mode===mode));
  document.querySelector('output').textContent='SSIM '+v.ssim.toFixed(4)+' · Edge '+v.edge_px.toFixed(2)
      +' px · Y error '+v.luma_mae.toFixed(2)+' · Flicker '+v.flicker.toFixed(2);
}}
sel.onchange=show; range.oninput=()=>b.style.opacity=range.value/100;
document.querySelectorAll('[data-mode]').forEach(el=>el.onclick=()=>{{mode=el.dataset.mode; show()}});
document.querySelectorAll('[data-n]').forEach(el=>el.onclick=()=>{{sel.value=el.dataset.n;show();
  document.querySelector('#inspect').scrollIntoView()}});
document.querySelector('#zoom').onclick=e=>e.target.setAttribute('aria-pressed',proof.classList.toggle('zoom'));
proof.onpointermove=e=>{{
  const r=e.target.parentNode.getBoundingClientRect();
  if(e.target.tagName==='IMG') proof.style.setProperty('--xy',100*(e.clientX-r.left)/r.width+'% '
      +100*(e.clientY-r.top)/r.height+'%');
}};
show();
</script></html>""", encoding="utf8")
