# Nian & Sha · 年与煞 — 3D Ink Scroll Cinema

<p align="center">
  <img src="docs/og-preview.jpg" alt="Nian & Sha (年与煞) — 3D Ink Scroll Cinema" width="100%" />
</p>

<p align="center">
  <a href="https://kaushalboii.github.io/tink/"><strong>Live 3D Scroll Cinema</strong></a> ·
  <a href="https://kaushalboii.github.io/tink/?debug=1"><strong>Pacing Inspector</strong></a> ·
  <a href="https://kaushalboii.github.io/tink/aintinai.html"><strong>Companion Film: Aintinai</strong></a> ·
  <a href="https://github.com/kaushalboii/tink/tree/story/nian-and-sha"><strong>Branch: <code>story/nian-and-sha</code></strong></a> ·
  <a href="https://github.com/kaushalboii/tink/releases"><strong>Releases</strong></a>
</p>

<p align="center">
  <img alt="Release" src="https://img.shields.io/badge/release-v1.0.0-c9332b?style=flat-square" />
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
| **Scroll Pacing** | `4200vh` track (`~2.72 s` per `100vh` screen scroll), spring `lerp = 0.048`, clamped step `maxStep = 0.0018/frame` |
| **Live Video** | `1280×540`, `30 fps`, BT.709 H.264 (`-g 15 -bf 0 +faststart`), `3,342` exact frames, `36.03 MiB` |
| **Comic Clouds** | Floating in 3D Z-space (`translateZ(85px)`); word-by-word reveal tied to the first `78%` of each chapter's scroll span |
| **Audio Sync** | Corner SVG sound button (`muted` = pure scroll-scrubbing; `unmuted` = continuous `48 kHz` orchestral playback with zero tug-of-war) |
| **Branding** | Custom `年` vermilion seal (`favicon.svg`, `favicon-32x32.png`, `apple-touch-icon.png`, `icon-512.png`), `site.webmanifest`, and `og-preview.jpg` |
| **Diagnostics** | Open with [`?debug=1`](https://kaushalboii.github.io/tink/?debug=1) to inspect live `sec/screen`, `scroll %`, `targetTime`, `videoTime`, and active driver |

---

## Companion Original Film — ஐந்திணை (Aintinai)

This repository also contains **[Tink v0.1.0 — ஐந்திணை (Aintinai)](https://kaushalboii.github.io/tink/aintinai.html)**, an original **45-second (`1920×810` @ `30 fps`)** Tamil Sangam procedural ink-wash short film with a synthesized **48 kHz Carnatic & nature score** (*tanpura*, *veena* with *gamaka*, *kuzhal*, *nadaswaram*, *mridangam*, temple bells, surf, rain, thunder, wind, and peacock cries).

![Neydal — Coromandel coast at dusk](docs/media/neydal.webp)

<p align="center">
  <img src="docs/media/opening.webp" width="49%" alt="Opening kolam and brass lamps" />
  <img src="docs/media/kurinji.webp" width="49%" alt="Kurinji Western Ghats waterfall and neelakurinji" />
  <img src="docs/media/marudam.webp" width="49%" alt="Marudam dawn paddy fields, lotus pond and cranes" />
  <img src="docs/media/mullai.webp" width="49%" alt="Mullai monsoon lightning and dancing peacocks" />
  <img src="docs/media/palai.webp" width="49%" alt="Palai ochre arid ridge and gnarled acacia" />
  <img src="docs/media/closing.webp" width="49%" alt="Closing palm-leaf folio with Purananuru 192" />
</p>

---

## References & Provenance

| Role | Source | Notes |
| --- | --- | --- |
| **Reference Engine & Animation Code** | [github.com/earthwalker17/xcm-ink](https://github.com/earthwalker17/xcm-ink) | Unofficial procedural animation study by `earthwalker17` (MIT software license). Provided the headless PySide6 CPU canvas, oblique nib model, scenes, lettering, and synthesized orchestral score rendered into `docs/xcm/`. |
| **Published Study Film** | [Watch XCM Ink V2 on YouTube](https://youtu.be/H33EuMPOm30) | Publicly linked V2 study showcase from `xcm-ink/README.md`. |
| **Underlying Film & Story IP** | *Boonie Bears: The Hidden Protector* (《熊出没·年年有熊》) | © Fantawild Animation. Referenced via the [official short clip](https://www.bilibili.com/video/BV1Y3PXz8EB2/). No affiliation, sponsorship, or endorsement. |
| **Companion Sangam Literature** | Public-domain classical Tamil poetry | *Aintinai* / *Kuruntokai* / *Purananuru 192* (*Kaniyan Pungundranar*). |

## Run Locally

```sh
git clone -b story/nian-and-sha https://github.com/kaushalboii/tink.git
cd tink
python3 -m http.server 8000 --directory docs
```

Open `http://localhost:8000` (or `http://localhost:8000/?debug=1`). To rebuild the companion **Aintinai** film from Python source:

```sh
uv sync
uv run tink doctor
uv run pytest -q
uv run tink build --resume
```

## License

The [MIT License](LICENSE) covers the original web presentation, the **Aintinai** Python engine/film, and original scripts in this repository. It grants no rights to *Boonie Bears: The Hidden Protector*, its characters, artwork, or associated IP belonging to Fantawild Animation.
