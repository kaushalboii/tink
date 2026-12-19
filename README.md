# Nian & Sha · 年与煞 — 3D Ink Scroll Cinema

<p align="center">
  <img src="docs/og-preview.jpg" alt="Nian & Sha (年与煞) — 3D Ink Scroll Cinema" width="100%" />
</p>

<p align="center">
  <a href="https://kaushalboii.github.io/tink/"><strong>Live 3D Scroll Cinema</strong></a> ·
  <a href="https://kaushalboii.github.io/tink/?debug=1"><strong>Pacing Inspector</strong></a> ·
  <a href="https://github.com/kaushalboii/tink/tree/story/nian-and-sha"><strong>Branch: <code>story/nian-and-sha</code></strong></a> ·
  <a href="https://github.com/kaushalboii/tink/releases"><strong>Releases</strong></a>
</p>

<p align="center">
  <img alt="Release" src="https://img.shields.io/badge/release-v1.2.0-c9332b?style=flat-square" />
  <img alt="Branch" src="https://img.shields.io/badge/branch-story%2Fnian--and--sha-e6b85c?style=flat-square" />
  <img alt="Video" src="https://img.shields.io/badge/video-1280×540%20@%2030fps-8c52c9?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-4e8a74?style=flat-square" />
</p>

A minimal, scroll-driven **3D ink cinema** retelling the story of **Nian and Sha (年与煞)** — born from primordial ink chaos, divided by human war and kindness, reunited through scarlet firecrackers, and lifted into daybreak.

Scrolling glides forward and backward through the full continuous **30 fps, 111.4 s** procedural film (`3,342` exact frames + `1,114`-note synthesized orchestral score) inside a floating `perspective(1400px)` 3D viewport, while floating comic thought clouds reveal each chapter's narration **one word at a time** tied strictly to your scroll progress.

---

## Story Gallery (`U01`–`U13`)

<p align="center">
  <img src="docs/xcm/frames/003_220.webp" width="49%" alt="U01 Primordial Ink vortex — birth of Nian and Sha" />
  <img src="docs/xcm/frames/021_910.webp" width="49%" alt="U04 The Rise of Sha — violet smoke vortex" />
  <img src="docs/xcm/frames/041_1746.webp" width="49%" alt="U07 Gifts from Strangers — red hawthorn sweet" />
  <img src="docs/xcm/frames/050_2121.webp" width="49%" alt="U08 The Healing Light — pupil pullback close-up" />
  <img src="docs/xcm/frames/057_2322.webp" width="49%" alt="U09 The Ruse & Beast — hair into ink sweeps" />
  <img src="docs/xcm/frames/068_2765.webp" width="49%" alt="U11 Scarlet & Gold — dual firecracker spirals" />
  <img src="docs/xcm/frames/078_3205.webp" width="49%" alt="U12 Daybreak — radiant charge" />
  <img src="docs/xcm/frames/084_3415.webp" width="49%" alt="U13 Hand-brushed closing calligraphy" />
</p>

## Keyboard Shortcuts

| Action | Shortcut | Notes |
| --- | --- | --- |
| **Edge-to-edge fullscreen** | **`F`** *(or double-click stage / corner icon)* | Fills 100% of the screen with **zero blank black bars** while staying completely scrollable with comic clouds |
| **Exit fullscreen** | **`Esc`** *(or **`F`**)* | Returns cleanly to the floating 3D cinema card |
| **Mute / Unmute orchestra** | **`M`** *(or corner speaker icon)* | Muted = pure scroll-scrubbing; unmuted = audio leads smoothly with zero tug-of-war |
| **Pacing inspector** | Append **`?debug=1`** | Shows live `sec/screen`, `scroll %`, `targetTime`, `videoTime`, and active driver |

## The 13 Chapters

| Unit | Timestamp | Chapter | Story beat |
| --- | --- | --- | --- |
| `U01` | 0:00 – 0:08 | **Primordial Ink** | Swirling ink chaos splits into Nian and Sha |
| `U02` | 0:08 – 0:14 | **Destruction & New Life** | Cracked earth wakes into green blades and blossoms |
| `U03` | 0:14 – 0:23 | **Rival Clans** | Human tribes clash across plains of ash |
| `U04` | 0:23 – 0:34 | **The Rise of Sha** | Violet smoke vortex towers over crumbling cities |
| `U05` | 0:34 – 0:39 | **Nian Falls** | Nian dives against the storm and falls from the sky |
| `U06` | 0:39 – 0:50 | **The Lotus Pond** | One white stroke quiets the storm into still water |
| `U07` | 0:50 – 1:04 | **Gifts from Strangers** | A child offers a red hawthorn sweet under plum blossoms |
| `U08` | 1:04 – 1:14 | **The Healing Light** | Camera pulls through her pupil as warmth heals her |
| `U09` | 1:14 – 1:23 | **The Ruse & Beast** | Hair shatters into three sweeping ink drawings |
| `U10` | 1:23 – 1:28 | **A Whispered Secret** | Lantern streets spread the red-and-firecracker rumor |
| `U11` | 1:28 – 1:39 | **Scarlet & Gold** | Dual firecracker spirals burst into joy and sparks |
| `U12` | 1:39 – 1:48 | **Daybreak** | Multi-hue radiant charge pierces Sha's darkness |
| `U13` | 1:48 – 1:51 | **End Title** | Dry split-hair brush calligraphy closing mark |

## Experience Design & Tuning

| Layer | Implementation |
| --- | --- |
| **3D Viewport** | CSS `perspective(1400px)` `preserve-3d` slab, calm `±2.2° / ±1.5°` waves, mouse-reactive tilt, specular glare, color halo, and parallax ink particles |
| **Fullscreen Mode** | Document-level Fullscreen API expands the viewport to `100vw × 100vh` (`object-fit: cover`, `border-radius: 0`, zero black bars) while keeping scrolling and comic clouds active |
| **Scroll Pacing** | `4200vh` track (`~2.72 s` per `100vh` screen scroll), spring `lerp = 0.048`, clamped step `maxStep = 0.0018/frame` |
| **Live Video** | `1280×540`, `30 fps`, BT.709 H.264 (`-g 15 -bf 0 +faststart`), `3,342` exact frames, `36.03 MiB` |
| **Comic Clouds** | Floating in 3D Z-space (`translateZ(85px)`); word-by-word reveal tied to the first `78%` of each chapter's scroll span |
| **Branding** | Custom `年` vermilion seal (`favicon.svg`, `favicon-32x32.png`, `apple-touch-icon.png`, `icon-512.png`), `site.webmanifest`, and `og-preview.jpg` |

## References & Provenance

| Role | Source | Notes |
| --- | --- | --- |
| **Reference Engine & Animation Code** | [github.com/earthwalker17/xcm-ink](https://github.com/earthwalker17/xcm-ink) | Unofficial procedural animation study by `earthwalker17` (MIT software license). Provided the headless PySide6 CPU canvas, oblique nib model, scenes, lettering, and synthesized orchestral score rendered into `docs/xcm/`. |
| **Published Study Film** | [Watch XCM Ink V2 on YouTube](https://youtu.be/H33EuMPOm30) | Publicly linked V2 study showcase from `xcm-ink/README.md`. |
| **Underlying Film & Story IP** | *Boonie Bears: The Hidden Protector* (《熊出没·年年有熊》) | © Fantawild Animation. Referenced via the [official short clip](https://www.bilibili.com/video/BV1Y3PXz8EB2/). No affiliation, sponsorship, or endorsement. |

## Repository Structure

```text
docs/
  index.html            # Nian & Sha — 3D scroll cinema + fullscreen engine
  favicon.svg           # Vector 年 ink-seal favicon
  favicon-32x32.png     # 32px PNG favicon
  apple-touch-icon.png  # 180px iOS touch icon
  icon-512.png          # 512px web manifest icon
  og-preview.jpg        # 1200×630 Open Graph preview card
  site.webmanifest      # Web app metadata
  xcm/
    XCM-Ink-V2-Flow.mp4 # Continuous 30 fps BT.709 film + synthesized orchestra
    manifest.json       # Frame metadata for all 86 key plates
    frames/             # 86 exact 1280×540 WebP plates (U01–U13)
```

## Run Locally

```sh
git clone -b story/nian-and-sha https://github.com/kaushalboii/tink.git
cd tink
python3 -m http.server 8000 --directory docs
```

Open `http://localhost:8000` (press `F` for edge-to-edge fullscreen, `M` for sound, or open `http://localhost:8000/?debug=1` for live pacing stats).

## License

The [MIT License](LICENSE) covers the web presentation and original scripts in this repository. It grants no rights to *Boonie Bears: The Hidden Protector*, its characters, artwork, or associated IP belonging to Fantawild Animation.
