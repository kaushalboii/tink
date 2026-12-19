"""Read-only diagnostics for the V2 art passes. No dependency from the film."""

import csv
from math import isfinite
from pathlib import Path
from statistics import fmean

from .timeline import IN, OUT, LOCAL

# These windows stay fixed even if the drawing modules change.
NIAN = ((1124, 1217), (2010, 2581), (3122, 3259))
ENSEMBLE = ((510, 789), (1478, 1574), (1598, 2010), (2581, 2747))
WINDOWS = {
    "Story": ((IN, OUT),),
    "Nian": NIAN,
    "Ensemble": ENSEMBLE,
    "Acting": NIAN + ENSEMBLE,
}


def measurements(rows):
    """Frame-weighted means over fixed source intervals, never frame-wise maxima."""
    values = []
    for n, row in enumerate(rows, IN):
        if int(row["source"]) != n or int(row["frame"]) != n - IN:
            raise ValueError(f"Expected source frame {n} and output frame {n-IN}")
        ssim, edge = float(row["ssim"]), float(row["edge_px"])
        if not (isfinite(ssim) and isfinite(edge)):
            raise ValueError(f"Missing measurement at source frame {n}")
        values.append((ssim, edge))
    if len(values) != OUT - IN:
        raise ValueError(f"Expected {OUT-IN} story frames, found {len(values)}")
    for name, ranges in WINDOWS.items():
        sample = [pair for a, b in ranges for pair in values[a-IN:b-IN]]
        yield name, len(sample), fmean(s for s, _ in sample), fmean(e for _, e in sample)


def _ink(face):
    """Measure the ink bounds on the native grid before normalizing display height."""
    import cv2 as cv
    import numpy as np

    x, y, w, h = cv.boundingRect((face > 128).astype(np.uint8))
    if not h:
        raise ValueError("Empty caption in comparison")
    cropped = face[y:y+h, x:x+w]
    image = cv.resize(cropped, (round(64*w/h), 64), interpolation=cv.INTER_AREA)
    return image, w/h, float((cropped > 128).mean())


def pen_proof(folder):
    """Only pair identical lines. Keep the original width-to-height ratio."""
    import cv2 as cv
    import numpy as np
    from xcm import lettering as v1
    from xcm.engine import canvas
    from xcm.timeline import init_cpu
    from .lettering import CUES, caption

    init_cpu()
    old = v1._read_cues()
    pairs = [(i, j) for i, cue in enumerate(old) for j, current in enumerate(CUES)
             if cue["zh"] == current[2]]
    if len(pairs) != 10 or any(not old[i].get("paths") for i, _ in pairs):
        raise ValueError("Expected ten identical lines with fitted V1 brush outlines")
    surface = canvas.Surface(2560, 220)
    c = surface.getCanvas()
    c.scale(2, 2)
    c.translate(0, -412)
    rows = []
    stats = []
    for i, j in pairs:
        a, b, _, _ = CUES[j]
        c.clear(0xff000000)
        caption(c, (a + b) // 2)
        # Green on black isolates white ink before paper. Rows 412..486
        # in the director's field end in the gap above the English line.
        left, aspect1, ink1 = _ink(v1._glyphs(i))
        right, aspect2, ink2 = _ink(surface.pixels()[:150, :, 1])
        rows.append(((i+1, left), (j+1, right)))
        stats.append((i+1, j+1, aspect2/aspect1, ink2/ink1))
    width = max(img.shape[1] for pair in rows for _, img in pair) + 40
    sheet = np.zeros((108*len(rows), 2*width), np.uint8)
    for k, pair in enumerate(rows):
        for side, (index, img) in enumerate(pair):
            x = side*width + (width-img.shape[1])//2
            y = k*108 + 27
            sheet[y:y+64, x:x+img.shape[1]] = img
            cv.putText(sheet, f"V{side+1}   {index:02}", (side*width+14, y-9),
                       cv.FONT_HERSHEY_SIMPLEX, .46, 169, 1, cv.LINE_AA)
    folder.mkdir(parents=True, exist_ok=True)
    if not cv.imwrite(str(folder/"pairs.png"), sheet):
        raise OSError("Cannot write the private lettering proof")
    with (folder/"pairs.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["v1_cue", "v2_cue", "aspect_ratio_v2_over_v1", "ink_fraction_v2_over_v1"])
        writer.writerows(stats)
    for name, index in (("aspect", 2), ("ink fraction", 3)):
        errors = [abs(row[index]-1) for row in stats]
        print(f"{name} mean absolute relative error {fmean(errors):.1%}, maximum {max(errors):.1%}")
    print(folder/"pairs.png")


def review(report: Path | None, lettering: bool):
    if report is not None or not lettering:
        source = (report or LOCAL/"report")/"frames.csv"
        if not source.is_file():
            raise FileNotFoundError(f"{source} missing. Run the optional local xcm v2 compare first.")
        print(source)
        print("Window      Frames      SSIM    Edge px")
        with source.open(encoding="utf8", newline="") as f:
            for name, count, ssim, edge in measurements(csv.DictReader(f)):
                print(f"{name:10}  {count:6d}   {ssim:.5f}    {edge:.4f}")
    if lettering:
        pen_proof(LOCAL/"lettering-review")
