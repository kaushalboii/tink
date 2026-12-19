# Tink · XCM Ink 3D Scroll Cinema & ஐந்திணை (Aintinai)

<p align="center">
  <img src="docs/og-preview.jpg" alt="XCM Ink V2 — 3D Scroll Cinema preview" width="100%" />
</p>

<p align="center">
  <a href="https://kaushalboii.github.io/tink/"><strong>Live 3D Scroll Cinema</strong></a> ·
  <a href="https://kaushalboii.github.io/tink/aintinai.html"><strong>Aintinai Tamil Film (v0.1.0)</strong></a> ·
  <a href="https://kaushalboii.github.io/tink/?debug=1"><strong>Pacing Inspector</strong></a> ·
  <a href="https://github.com/kaushalboii/tink/releases"><strong>Releases</strong></a>
</p>

<p align="center">
  <img alt="Release" src="https://img.shields.io/badge/release-v1.0.0-c9332b?style=flat-square" />
  <img alt="Video" src="https://img.shields.io/badge/video-1280×540%20@%2030fps-e6b85c?style=flat-square" />
  <img alt="Audio" src="https://img.shields.io/badge/audio-48kHz%20synth-8c52c9?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-4e8a74?style=flat-square" />
</p>

Two procedural CPU-rendered ink-wash experiences living in one repository:

1. **[XCM Ink V2 — 3D Scroll Cinema (`v1.0.0`)](https://kaushalboii.github.io/tink/)** — An ultra-minimal floating 3D cinema viewport where scrolling smoothly glides forward and backward through the full continuous **30 fps, 111.4 s** `XCM-Ink-V2-Flow.mp4` (`3,342` exact frames + synthesized `1,114`-note orchestral score). Floating comic thought clouds appear in 3D Z-space in front of the screen and type out each chapter word by word strictly tied to your scroll progress.
2. **[Tink — ஐந்திணை / Aintinai (`v0.1.0`)](https://kaushalboii.github.io/tink/aintinai.html)** — An original **45-second** procedural ink-wash short film celebrating Tamil Nadu's five classical Sangam landscapes, painted with a headless PySide6 oblique nib engine, stationary palm-leaf (*olai chuvadi*) paper grain, shaped Tamil/English captions, and a synthesized Carnatic/nature soundtrack.

---

## XCM Ink V2 — 3D Scroll Cinema

Scroll through all **13 chapters (`U01`–`U13`)** inside a CSS `perspective(1400px)` floating slab with calm mouse-reactive tilt, depth-offset color halo, specular reflection, and parallax floating ink particles.

<p align="center">
  <img src="docs/xcm/frames/003_220.webp" width="49%" alt="U01 Primordial Ink vortex" />
  <img src="docs/xcm/frames/021_910.webp" width="49%" alt="U04 Rise of Sha violet vortex" />
  <img src="docs/xcm/frames/041_1746.webp" width="49%" alt="U07 Gifts from Strangers under plum blossoms" />
  <img src="docs/xcm/frames/050_2121.webp" width="49%" alt="U08 The Healing Light close-up" />
  <img src="docs/xcm/frames/057_2322.webp" width="49%" alt="U09 Ink-sweep hair transformation" />
  <img src="docs/xcm/frames/068_2765.webp" width="49%" alt="U11 Scarlet and gold firecracker spirals" />
  <img src="docs/xcm/frames/078_3205.webp" width="49%" alt="U12 Daybreak radiant charge" />
  <img src="docs/xcm/frames/084_3415.webp" width="49%" alt="U13 Hand-brushed closing calligraphy" />
</p>

### Interaction & tuning

| Feature | Setting | Notes |
| --- | --- | --- |
| **Scroll track** | `4200vh` | `~2.72 s` of video per `100vh` screen scroll |
| **Spring smoothing** | `lerp = 0.048`, `maxStep = 0.0018` | Caps trackpad flicks so motion stays weighty and silky |
| **Video stream** | `1280×540`, `30 fps`, BT.709 H.264 | `-g 15 -bf 0 +faststart` keyframes every `0.5 s` for smooth scrubbing |
| **Comic clouds** | Scroll-tied word reveal | Words appear across the first `78%` of each chapter; stop scrolling to pause |
| **Audio toggle** | Corner icon button (bottom right) | Muted = pure scroll-scrub; Unmuted = audio leads smoothly with zero snap-back |
| **Debug HUD** | Append `?debug=1` | Shows live `sec/screen`, `scroll %`, `targetTime`, `videoTime`, `chapter %`, and driver |

### All 13 Chapters (`docs/xcm/`)

| Unit | Timestamp | Chapter | Visual beat |
| --- | --- | --- | --- |
| `U01` | 0:00 – 0:08 | **Primordial Ink** | Swirling ink vortex giving birth to Nian and Sha |
| `U02` | 0:08 – 0:14 | **Destruction & New Life** | Cracked riverbed waking into green shoots and blossoms |
| `U03` | 0:14 – 0:23 | **Rival Clans** | Layered human tribe silhouettes marching through ash |
| `U04` | 0:23 – 0:34 | **The Rise of Sha** | Violet smoke vortex towering over crumbling cities |
| `U05` | 0:34 – 0:39 | **Nian Falls** | Nian thrown from the sky with trailing cloth |
| `U06` | 0:39 – 0:50 | **The Lotus Pond** | Single white stroke turning storm into quiet water |
| `U07` | 0:50 – 1:04 | **Gifts from Strangers** | Child handing a red hawthorn sweet under plum blossoms |
| `U08` | 1:04 – 1:14 | **The Healing Light** | Pupil-anchored camera pullback into Nian's close-up |
| `U09` | 1:14 – 1:23 | **The Ruse & Beast** | Three-drawing hair-to-ink-sweep transformation |
| `U10` | 1:23 – 1:28 | **A Whispered Secret** | Lantern streets, red scrolls, and the firecracker rumor |
| `U11` | 1:28 – 1:39 | **Scarlet & Gold** | Dual scarlet firecracker spirals bursting in sparks |
| `U12` | 1:39 – 1:48 | **Daybreak** | Multi-hue radiant charge piercing Sha's darkness |
| `U13` | 1:48 – 1:51 | **End Title** | Dry split-hair brush calligraphy closing mark |

---

## Tink v0.1.0 — ஐந்திணை (Aintinai: Five Sangam Landscapes)

A self-contained **45-second (`1,350` frames, `1920×810` @ `30 fps`)** ink-wash short film inspired by classical Tamil Sangam literature, rendered from Python with a synthesized **48 kHz stereo Carnatic & nature score** (*tanpura*, *veena* with *gamaka* glides, *kuzhal*, *nadaswaram*, *mridangam*, bronze temple bells, surf, rain, thunder, wind, and peacock cries).

![Neydal — Coromandel coast at dusk](docs/media/neydal.webp)

<p align="center">
  <img src="docs/media/opening.webp" width="49%" alt="Opening kolam and brass lamps" />
  <img src="docs/media/kurinji.webp" width="49%" alt="Kurinji Western Ghats waterfall and neelakurinji" />
  <img src="docs/media/marudam.webp" width="49%" alt="Marudam dawn paddy fields, lotus pond and cranes" />
  <img src="docs/media/mullai.webp" width="49%" alt="Mullai monsoon lightning and dancing peacocks" />
  <img src="docs/media/palai.webp" width="49%" alt="Palai ochre arid ridge and gnarled acacia" />
  <img src="docs/media/closing.webp" width="49%" alt="Closing palm-leaf folio with Purananuru 192" />
</p>

| Unit | Time | Tamil | Landscape | Sound & craft |
| --- | --- | --- | --- | --- |
| `U01` | 0:00 – 0:05 | ஐந்திணை | **Opening Folio** | Animated *sikku kolam*, brass *kutthu vilakku*, tanpura & bell |
| `U02` | 0:05 – 0:12 | நெய்தல் | **Neydal (Coast)** | *Kattumaram*, grounded lighthouse cape, ocean surf & *kuzhal* |
| `U03` | 0:12 – 0:19 | குறிஞ்சி | **Kurinji (Hills)** | Tapered waterfall, mist parallax, *Neelakurinji*, *Mohanam* flute |
| `U04` | 0:19 – 0:26 | மருதம் | **Marudam (Plains)** | Chola *gopuram*, lotus pond, cranes & *mridangam* pulse |
| `U05` | 0:26 – 0:33 | முல்லை | **Mullai (Forest)** | Lightning flashes, rain, peacock *thogai* & *nadaswaram* |
| `U06` | 0:33 – 0:40 | பாலை | **Palai (Arid)** | Dry split-hair brush strata, gnarled acacia, ochre wind & *veena* |
| `U07` | 0:40 – 0:45 | நிறைவு | **Closing** | Five *tinai* emblems uniting around *Purananuru 192* |

---

## Repository structure

```text
docs/
  index.html            # XCM Ink V2 — minimal 3D scroll-driven cinema
  aintinai.html         # Tink v0.1.0 — Aintinai film player & oblique nib lab
  favicon.svg           # Vector ink-seal favicon
  favicon-32x32.png     # 32px PNG favicon
  apple-touch-icon.png  # 180px iOS touch icon
  icon-512.png          # 512px web manifest icon
  og-preview.jpg        # 1200×630 Open Graph preview card
  site.webmanifest      # Web app metadata
  xcm/
    XCM-Ink-V2-Flow.mp4 # Continuous 30 fps BT.709 film + synthesized orchestra
    manifest.json       # Frame metadata for all 86 key plates
    frames/             # 86 exact 1280×540 WebP plates (U01–U13)
  media/
    Tink-Aintinai-V1.mp4
    Tink-Aintinai-V1.{ta,en}.vtt
    *.webp              # 7 poster stills for Aintinai
tink/
  engine/               # Headless Qt canvas, oblique nib brush, olai paper
  shots/                # U01–U07 procedural Tamil landscape scenes
  lettering/            # Bilingual Tamil/English burn-in + SRT/VTT/ASS export
  music/                # Pure NumPy/SciPy Carnatic/nature synthesizer
  render.py             # Content-addressed FFV1 reel renderer
  deliver.py            # Master mux, BT.709 MP4 export, ffprobe/PyAV checks
  cli.py                # `tink` CLI entrypoint
tests/                  # Determinism, timeline, lettering & audio checks
```

## Build & preview locally

Requires [uv](https://docs.astral.sh/uv/), Python 3.11, and FFmpeg/ffprobe with `ffv1`, `libx264`, and `aac`.

```sh
git clone https://github.com/kaushalboii/tink.git
cd tink
uv sync
uv run tink doctor
uv run pytest -q
uv run tink build --resume

# Preview the GitHub Pages site locally
python3 -m http.server 8000 --directory docs
```

Open `http://localhost:8000` (or `http://localhost:8000/?debug=1` for live pacing stats) and `http://localhost:8000/aintinai.html`.

## Credits & License

- **MIT License** ([LICENSE](LICENSE)) covers original code, the **Aintinai** film, and the **3D Scroll Cinema** web presentation.
- The scroll showcase visualizes frames and synthesized music rendered from [XCM Ink](https://github.com/earthwalker17/xcm-ink) (MIT software license), an unofficial AI-assisted animation study of *Boonie Bears: The Hidden Protector*. Original film and characters belong to Fantawild Animation; this project has no affiliation, sponsorship, or endorsement.
