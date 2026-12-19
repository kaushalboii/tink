"""Author and synthesize the complete V2 stereo program on the picture clock."""

from xcm.sound import _write_pcm
from xcm.v2.timeline import OUTPUT, BASENAME
from .score import composition
from .studio import Stage


def build():
    stage = Stage()
    notes = composition()
    for i, note in enumerate(notes):
        stage.play(note)
        if (i+1) % 200 == 0:
            print(f"Orchestra {i+1}/{len(notes)}", flush=True)
    path = OUTPUT / f"{BASENAME}-Soundtrack.wav"
    _write_pcm(path, stage.master())
    return path
