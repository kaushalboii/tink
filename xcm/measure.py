"""Stream a local reference once, storing time and motion measurements only."""
from pathlib import Path
import av
import numpy as np

from .timeline import W, H, FPS, LENGTH, ROOT, UNITS, save, digest, Meter, init_cpu


def analyze(source: Path):
    import cv2 as cv
    init_cpu()
    rows, prev = [], None
    meter = Meter("measure")
    with av.open(str(source)) as file:
        stream = file.streams.video[0]
        if (stream.width, stream.height) != (W, H) or abs(float(stream.average_rate)-FPS) > .001:
            raise ValueError("This production profile expects 1280x720 at 30 fps.")
        stream.codec_context.thread_count = 2
        for n, frame in enumerate(file.decode(stream)):
            if abs(frame.time - n/FPS) > .002:
                raise ValueError(f"Unexpected frame timestamp at {n}")
            grey = frame.reformat(width=320, height=180, format="gray").to_ndarray()
            # Keep the subtitle strip out of camera-motion fitting.
            roi = grey[:150]
            row = {"frame": n, "pts": frame.pts, "t": frame.time, "tone": round(float(grey.mean()), 2),
                   "change": 0., "move": [0.,0.], "travel": 0., "hold": False}
            if prev is not None:
                delta = cv.absdiff(prev, roi)
                row["change"] = round(float(delta.mean()), 3)
                row["hold"] = row["change"] < .4 and int(np.count_nonzero(delta > 15)) < 15
                if not row["hold"]:
                    flow = cv.calcOpticalFlowFarneback(prev, roi, None, .5, 3, 19, 2, 5, 1.1, 0)
                    moving = flow[::5, ::5].reshape(-1, 2) * 4.
                    row["move"] = np.median(moving, axis=0).round(2).astype(float).tolist()
                    row["travel"] = round(float(np.percentile(np.linalg.norm(moving, axis=1), 90)), 3)
            prev = roi
            rows.append(row)
            if (n+1)%150 == 0:
                meter.log(n+1,LENGTH)
        if len(rows)!=LENGTH:
            raise ValueError(f"Expected {LENGTH} display frames, got {len(rows)}.")
        data = {"source": str(source.resolve()), "sha256": digest(source), "shots": UNITS,
                "time_base": str(stream.time_base), "frames": rows}
    save(ROOT/"analysis.json",data)
    meter.log(len(rows),LENGTH)
