"""Public-build and isolation tests with no study media."""
from pathlib import Path
import shutil
import wave

import numpy as np
import pytest

from xcm.timeline import digest, init_cpu, save
from xcm.v2 import deliver, render, review
from xcm.v2.timeline import IN, OUT, END, W, H, LENGTH, UNITS, STUDIES, unit_at


def test_edit_on_source_clock():
    seen = [n for u in UNITS.values() for n in range(u.start,u.end)]
    assert seen == list(range(IN,END))
    assert OUT-IN==3240 and LENGTH==3342 and W*27==H*64
    assert all(IN <= a < b <= OUT for a,b in STUDIES.values())


def test_seekable_actors_and_paper(tmp_path,monkeypatch):
    init_cpu()
    monkeypatch.chdir(tmp_path)
    scene = render.Stage(False)
    a = scene.frame(2115)
    assert not np.array_equal(a,scene.frame(2400))
    np.testing.assert_array_equal(a,scene.frame(2115))
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("n",[110,345,381,605,894,937,1140,1332,1500,1690,1777,1805,
                              1848,1980,2099,2173,2226,2394,2525,2612,2713,2771,
                              2801,2866,2967,3032,3085,3190,3311,3390])
def test_draw_without_inputs(n,tmp_path,monkeypatch):
    init_cpu()
    monkeypatch.chdir(tmp_path)
    frame = render.Stage(False).frame(n)
    assert frame.shape==(540,1280,3) and frame.dtype==np.uint8
    assert np.ptp(frame)>26, unit_at(n)
    assert not list(tmp_path.iterdir())


def test_mane_crosses_the_frame_before_the_change():
    init_cpu()
    stage = render.Stage(False)
    for n in (2322,2324,2326,2328,2331):
        picture=stage.frame(n,subtitles=False)
        assert (picture[:390,:,1]<105).mean() > .08, n


def test_all_seven_villagers_react(monkeypatch):
    from xcm.v2.characters import retreat
    init_cpu()
    poses = {}
    person = retreat._villager

    def record(canvas, x, y, size, angle, style, brace, wind, flick):
        poses[style] = (x, y, size, angle)
        return person(canvas, x, y, size, angle, style, brace, wind, flick)

    monkeypatch.setattr(retreat, "_villager", record)
    stage = render.Stage(False)
    stage.frame(2555, subtitles=False)
    positions = [p[0] for p in poses.values()]
    assert len(set(positions)) == 7
    assert min(positions) < 128 and max(positions) > 1152
    before = poses.copy()
    poses.clear()
    stage.frame(2567, subtitles=False)
    assert poses.keys() == before.keys()
    assert all(p != before[style] for style, p in poses.items())


def test_private_files_never_enter_signature(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)
    original = render.signature(UNITS["U03"],"final")
    (tmp_path/"private").mkdir()
    (tmp_path/"private"/"cues.json").write_text("bad json")
    (tmp_path/"xcm-v2.MP4").write_bytes(b"invalid")
    assert original==render.signature(UNITS["U03"],"final")
    assert original!=render.signature(UNITS["U03"],"preview")
    assert original!=render.signature(UNITS["U02"],"final")


def test_cache_rejects_partial_and_stale(tmp_path):
    path = tmp_path/"U02.mkv"
    assert not render.verified(path,"expected")
    path.write_bytes(b"complete")
    rec = path.with_suffix(".mkv.json")
    save(rec,dict(inputs="expected",checksum=digest(path)))
    assert render.verified(path,"expected")
    assert not render.verified(path,"new code")
    path.write_bytes(b"truncated")
    assert not render.verified(path,"expected")
    rec.write_text("{")
    assert not render.verified(path,"expected")


def test_stale_render_does_not_export(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(deliver,"_check_sound",lambda: None)
    monkeypatch.setattr(deliver,"space",lambda: None)
    with pytest.raises(ValueError,match="U01"):
        deliver.export()
    assert not (tmp_path/"output").exists()


@pytest.mark.skipif(not shutil.which("ffmpeg"),reason="FFmpeg needed for stream test")
def test_roundtrip_and_resume(tmp_path,monkeypatch):
    """Interrupt a tiny reel, rebuild and verify both containers with a short clock."""
    from xcm.v2.timeline import Unit
    from xcm.v2.lettering import export
    monkeypatch.chdir(tmp_path)
    units={"U01":Unit(IN,IN+7,"origins","a"),"U02":Unit(IN+7,IN+18,"origins","b")}
    for module in (render,deliver):
        monkeypatch.setattr(module,"UNITS",units)
        monkeypatch.setattr(module,"space",lambda: None)
    monkeypatch.setattr(deliver,"W",320)
    monkeypatch.setattr(deliver,"H",136)
    monkeypatch.setattr(deliver,"LENGTH",18)
    monkeypatch.setattr(deliver,"SAMPLES",28800)
    class Tiny:
        def __init__(self,final):
            self.size=(320,136)

        def frame(self,n):
            if n==110 and stop:
                raise RuntimeError("Interrupted")
            return np.full((136,320,3),n,np.uint8)
    monkeypatch.setattr(render,"Stage",Tiny)
    stop=True
    with pytest.raises(RuntimeError,match="Interrupted"):
        render.render(units)
    assert render.reel("U01").exists() and not render.reel("U02").exists()
    stamp = render.reel("U01").stat().st_mtime_ns
    stop=False
    render.render(units,resume=True)
    assert stamp==render.reel("U01").stat().st_mtime_ns
    export(deliver.OUTPUT)
    with wave.open(str(deliver.WAV),"wb") as f:
        f.setparams((2,3,48000,28800,"NONE","NONE"))
        raw=(np.sin(np.arange(28800)*.05)*1e6).astype("<i4")
        f.writeframes(np.repeat(raw,2).view(np.uint8).reshape(-1,4)[:,:3].tobytes())
    deliver.export()
    assert deliver.verify()["samples_per_channel"]==28800
    assert not Path("output/XCM-Ink.mp4").exists()


def test_trim_and_analysis_geometry():
    import av
    packed = np.full((810,1280),128,np.uint8)
    packed[:48]=235
    packed[48:416]=16
    packed[416:540]=235
    a,u,v=review._picture(av.VideoFrame.from_ndarray(packed,format="yuv420p"))
    assert not a.any() and u.shape==v.shape==(184,640)
    assert u.min()==v.max()==128
