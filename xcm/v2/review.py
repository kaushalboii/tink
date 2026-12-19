"""Private reference diagnostics. Never imported by the public build path."""
import csv
from html import escape
from pathlib import Path

import av
import cv2 as cv
import numpy as np

from xcm.quality import LUMA, _edges, _movement, _palette, _ssim, _timing, _track
from xcm.timeline import digest, init_cpu, save, Meter
from .timeline import IN, OUT, FPS, LOCAL, UNITS, unit_at
from .deliver import MOVIE

SAMPLES = (116,174,240,323,361,425,465,582,617,656,720,801,936,986,1060,1129,1140,
           1186,1218,1278,1332,1450,1502,1555,1598,1644,1694,1746,1776,1803,1845,
           1867,1904,1984,2024,2081,2099,2116,2154,2194,2254,2300,2326,2340,2397,
           2460,2525,2581,2608,2640,2694,2728,2763,2786,2804,2857,2883,2934,2967,
           2999,3051,3085,3111,3155,3188,3214,3250,3300,3320)


def _pictures(container,reference):
    video = container.streams.video[0]
    video.codec_context.thread_count=2
    if (video.width,video.height)!=((1280,540) if reference else (2560,1080)):
        raise ValueError("Expected the wide 540-line study or the 1080-line release")
    skip = IN if reference else 0
    for i,frame in enumerate(container.decode(video)):
        if frame.time is None or abs(frame.time-i/FPS)>.002:
            raise ValueError(f"Unexpected display time at {i}")
        if skip <= i < skip+OUT-IN:
            yield frame
        if i>=skip+OUT-IN:
            return


def _plane(frame,i):
    p = frame.planes[i]
    raw = np.frombuffer(p,np.uint8).reshape(-1,p.line_size)
    # The top 48 source rows contain the platform marks, the bottom 124 the titles.
    scale = p.width/1280
    source = raw[round(48*scale):round(416*scale),:p.width]
    return cv.resize(source,(640,184),interpolation=cv.INTER_AREA)


def _picture(frame):
    return cv.LUT(_plane(frame,0),LUMA),_plane(frame,1),_plane(frame,2)


def _pair(folder,n,a,b):
    pair = [cv.resize(f.to_ndarray(format="bgr24",src_colorspace="ITU709"),
                      (960,405),interpolation=cv.INTER_AREA) for f in (a,b)]
    heat = cv.applyColorMap(cv.absdiff(*pair).max(axis=2),cv.COLORMAP_INFERNO)
    path = folder/f"{n:04}.jpg"
    if not cv.imwrite(str(path),np.vstack([*pair,heat]),[cv.IMWRITE_JPEG_QUALITY,90]):
        raise OSError(path)


def _csv(target,rows):
    if rows:
        with target.open("w",newline="",encoding="utf8") as stream:
            writer=csv.DictWriter(stream,fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)


def _summary(folder,rows,samples,tiny):
    events = _timing(rows,tiny)
    _csv(folder/"landmarks.csv",events)
    by_shot = []
    for name,u in UNITS.items():
        if u.start>=OUT:
            continue
        data=rows[u.start-IN:u.end-IN]
        values = {}
        for field in ("ssim","edge_px","chroma_mae","flicker","motion_px"):
            valid=[d[field] for d in data if d[field] is not None]
            values[field]=round(float(np.mean(valid)),4) if valid else None
        by_shot.append(dict(unit=name,count=len(data),name=u.name,**values,
                            worst=min(data,key=lambda x:x["ssim"])["source"]))
    _csv(folder/"units.csv",by_shot)
    summary = dict(units=by_shot,compared=len(rows),landmarks=len(events),
                   within_one=sum(abs(t["lag_frames"])<=1 for t in events),
                   mean_ssim=round(float(np.mean([d["ssim"] for d in rows])),5),
                   mean_edge=round(float(np.mean([d["edge_px"] for d in rows])),4))
    save(folder/"summary.json",summary)
    print(summary)
    html = """<!doctype html><html lang=en><meta charset=utf-8>
<title>Widescreen proof</title>
<style>body{max-width:1200px;margin:auto;background:#17151b;color:#efeae2;font:16px Georgia}
section{display:grid;grid-template-columns:1fr 1fr;gap:20px}img{width:100%}
a{color:#f9b087}figure{margin:0}figcaption{padding:8px 0}td,th{padding:5px;text-align:left}</style>
<h1>XCM Ink · Widescreen proof</h1>
<p>Local reference, encoded reconstruction, absolute RGB difference. Images show all text.
Scores compare rows 48–415 at half source size. Edge distances use source pixels.
Timing searches ±3 frames around peaks, so static or dissimilar compositions can be ambiguous.
The 102-frame end title has no corresponding footage.</p>
<p><a href="frames.csv">Measurements</a> · <a href="landmarks.csv">Timing candidates</a></p>
<table><tr><th>Unit<th>Shot<th>SSIM<th>Edge px<th>Worst frame"""
    for item in by_shot:
        worst=item["worst"]
        html+=f'<tr><td>{item["unit"]}<td>{escape(item["name"])}<td>{item["ssim"]}<td>{item["edge_px"]}<td><a href="#f{worst}">{worst}</a>'
    html+="</table><section>"
    for i in sorted(samples):
        html+=f'<figure id="f{i}"><figcaption>{unit_at(i)} · source {i} · output {i-IN}</figcaption><a href="{i:04}.jpg"><img loading="lazy" src="{i:04}.jpg"></a></figure>'
    (folder/"index.html").write_text(html+"</section></html>",encoding="utf8")


def inspect_reference(path: Path,compare=False):
    init_cpu()
    folder=LOCAL/("report" if compare else "analysis")
    folder.mkdir(parents=True,exist_ok=True)
    rows,tiny,samples = [],[],set(SAMPLES)
    previous = worst = None
    meter = Meter("Reference review")
    with av.open(str(path)) as ref:
        from contextlib import ExitStack
        with ExitStack() as opened:
            if compare:
                movie=opened.enter_context(av.open(str(MOVIE)))
                frames=_pictures(movie,False)
            for n,original in enumerate(_pictures(ref,True),IN):
                a,u,v=_picture(original)
                name=unit_at(n)
                prev=previous if previous is not None else (a,a)
                diff=cv.absdiff(prev[0],a)
                row=dict(unit=name,source=n,frame=n-IN,pts=original.pts,
                         tone=round(float(a.mean()),3),reference_motion=round(float(diff.mean()),4),
                         held=bool(diff.mean()<.4 and np.count_nonzero(diff>15)<60))
                if compare:
                    rendered=next(frames,None)
                    if rendered is None:
                        raise ValueError(f"Missing release frame {n-IN}")
                    b,uu,vv=_picture(rendered)
                    _,motion,flicker=_movement(a,b,previous)
                    row.update(ssim=round(_ssim(a,b),6),edge_px=round(_edges(a,b),4),
                               chroma_mae=round((cv.mean(cv.absdiff(u,uu))[0]+cv.mean(cv.absdiff(v,vv))[0])*.5,3),
                               palette=round((_palette(u,uu)+_palette(v,vv))*.5,4),
                               render_motion=round(motion,4),flicker=round(flicker,4),
                               **_track(a,b,previous,row["reference_motion"]))
                    previous=(a,b)
                    tiny.append(tuple(cv.resize(z,(80,23),interpolation=cv.INTER_AREA) for z in previous))
                    if worst is None or row["ssim"]<worst[0]:
                        worst=(row["ssim"],n,original,rendered)
                    if n in samples:
                        _pair(folder,n,original,rendered)
                    if n+1==UNITS[name].end:
                        if worst[1] not in samples:
                            _pair(folder,*worst[1:])
                            samples.add(worst[1])
                        worst=None
                else:
                    previous=(a,a)
                rows.append(row)
                if n+1==UNITS[name].end:
                    meter.log(len(rows),OUT-IN)
    if len(rows)!=OUT-IN:
        raise ValueError("The source clip ends before the white-out")
    _csv(folder/"frames.csv",rows)
    save(folder/"source.json",dict(sha256=digest(path),first=IN,end=OUT,count=len(rows)))
    if compare:
        _summary(folder,rows,samples,tiny)
    print(folder)
