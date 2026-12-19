# Tink — ஐந்திணை (Aintinai)

A 45-second procedural ink-wash short film celebrating Tamil Nadu's five classical Sangam landscapes (**Aintinai**), built from scratch in pure Python using a deterministic CPU nib renderer, stationary palm-leaf paper texture, bilingual Tamil/English captions, and a synthesized Carnatic/nature soundtrack.

**[Scroll-Driven XCM Ink V2 Experience](https://kaushalboii.github.io/tink/) · [Watch Aintinai v1 Film](https://kaushalboii.github.io/tink/aintinai.html) · [Build from source](#build-from-source) · [Architecture](#how-it-works)**

![Neydal — Coromandel coast at dusk](docs/media/neydal.webp)

## The Five Sangam Landscapes

| Unit | Time | Tamil | Landscape | Visual & Sonic Mood |
| --- | --- | --- | --- | --- |
| `U01` | 0:00–0:05 | ஐந்திணை | **Opening Folio** | Animated *sikku kolam*, brass *kutthu vilakku* lamps, tanpura drone & temple bell |
| `U02` | 0:05–0:12 | நெய்தல் | **Neydal (Coast)** | Vermilion sun, *kattumaram* silhouette, ocean surf, *kuzhal* & *veena* |
| `U03` | 0:12–0:19 | குறிஞ்சி | **Kurinji (Hills)** | Misty Western Ghats, waterfall cascade, blooming *Neelakurinji*, *Mohanam* flute |
| `U04` | 0:19–0:26 | மருதம் | **Marudam (Plains)** | Dawn paddy fields, lotus pond, cranes & *gopuram*, *mridangam* pulse |
| `U05` | 0:26–0:33 | முல்லை | **Mullai (Forest)** | Monsoon rain, forked lightning, dancing peacocks, peacock cry & *nadaswaram* |
| `U06` | 0:33–0:40 | பாலை | **Palai (Arid)** | Dry split-hair brush earth, gnarled acacia, ochre wind & low bent *veena* |
| `U07` | 0:40–0:45 | நிறைவு | **Closing** | Five *tinai* emblems uniting around Purananuru 192 |

<p align="center">
  <img src="docs/media/kurinji.webp" width="49%" alt="Kurinji hills" />
  <img src="docs/media/marudam.webp" width="49%" alt="Marudam plains" />
  <img src="docs/media/mullai.webp" width="49%" alt="Mullai monsoon" />
  <img src="docs/media/palai.webp" width="49%" alt="Palai arid ridge" />
</p>

## How It Works

Inspired by [XCM Ink](https://github.com/earthwalker17/xcm-ink)'s CPU-first vector & synthesis pipeline:

- **Seekable integer timeline** (`tink/timeline.py`): 7 independently renderable units (`U01`–`U07`, 1,350 frames @ 30 fps). Every frame renders deterministically from a cold start.
- **Headless Qt canvas & oblique nib engine** (`tink/engine/canvas.py`, `contour.py`): 2× supersampled (`2560×1080` → `1920×810`) offscreen `QPainter` routing strokes into a 3-layer nib ribbon (pale capillary fringe, split hairs, wet-to-dry core) plus a `dry=True` flying-white mode for *Palai*.
- **Stationary cotton / *olai chuvadi* paper** (`tink/engine/paper.py`): cached multi-scale relief and horizontal palm-leaf fibre grain warped via `cv.remap` with tiled capillary blur.
- **Bilingual lettering** (`tink/lettering/cues.py`): shaped Tamil (`Tamil Sangam MN` / `Noto Serif Tamil` fallback) + serif English burn-in and exported `.ta.srt`, `.en.srt`, `.ta.vtt`, `.en.vtt`, and `.ass` sidecars.
- **Synthesized Carnatic score & foley** (`tink/music/studio.py`, `score.py`): pure NumPy/SciPy synthesis of *tanpura*, *veena* (with *gamaka* glides), *kuzhal*, *nadaswaram*, *mridangam*, bronze temple bells, ocean surf, rain, thunder, wind, and peacock calls at 48 kHz 24-bit stereo PCM.
- **Content-addressed reels & delivery** (`tink/render.py`, `deliver.py`): SHA-256 signatures per unit, raw RGB piped to FFmpeg (`ffv1` lossless reels + BT.709 H.264/AAC MP4 with `+faststart`), and automated `ffprobe`/PyAV verification.

## Build from source

Requires [uv](https://docs.astral.sh/uv/), Python 3.11, and FFmpeg/ffprobe with `ffv1`, `libx264`, and `aac`.

```sh
git clone https://github.com/kaushalboii/tink.git
cd tink
uv sync
uv run tink doctor
uv run pytest -q
uv run tink build --resume
```

Outputs are written to `output/v1/`:
- `Tink-Aintinai-V1.mp4` (1920×810, 30 fps, BT.709 H.264 + AAC)
- `Tink-Aintinai-V1-Master.mkv` (lossless FFV1 + 24-bit stereo PCM)
- `Tink-Aintinai-V1-Soundtrack.wav` (48 kHz, 24-bit stereo)
- `Tink-Aintinai-V1.{ta,en}.{srt,vtt}` and `Tink-Aintinai-V1.ass`

For a single unit preview (silent, `1280×540`):

```sh
uv run tink list
uv run tink render --shot U05 --quality preview
```

## License

MIT License — see [LICENSE](LICENSE). All visuals, audio synthesis, and code are original procedural creations inspired by public-domain classical Tamil Sangam literature (*Aintinai* / *Kuruntokai* / *Purananuru 192*).
