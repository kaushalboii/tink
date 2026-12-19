# Nian & Sha · 年与煞 — 3D Ink Scroll Cinema

<p align="center">
  <img src="docs/og-preview.jpg" alt="Nian & Sha (年与煞) — 3D Ink Scroll Cinema" width="100%" />
</p>

<p align="center">
  <a href="https://kaushalboii.github.io/tink/"><strong>Live 3D Scroll Cinema</strong></a> ·
  <a href="https://kaushalboii.github.io/tink/?debug=1"><strong>Pacing Inspector</strong></a> ·
  <a href="https://github.com/kaushalboii/tink/tree/story/nian-and-sha"><strong>Branch: <code>story/nian-and-sha</code></strong></a> ·
  <a href="https://github.com/kaushalboii/tink/releases"><strong>Releases</strong></a> ·
  <a href="stories/TEMPLATE.md"><strong>Create Your Own Story</strong></a>
</p>

<p align="center">
  <img alt="Release" src="https://img.shields.io/badge/release-v1.3.0-c9332b?style=flat-square" />
  <img alt="Branch" src="https://img.shields.io/badge/branch-story%2Fnian--and--sha-e6b85c?style=flat-square" />
  <img alt="Video" src="https://img.shields.io/badge/video-1280×540%20@%2030fps-8c52c9?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-4e8a74?style=flat-square" />
</p>

A **complete, self-contained** procedural ink-wash film engine and **3D scroll cinema** builder retelling the story of **Nian and Sha (年与煞)** — born from primordial ink chaos, divided by human war and kindness, reunited through scarlet firecrackers, and lifted into daybreak.

Everything used to create the film, score, favicons, OG preview, keyframe plates, and scrollable 3D website lives right in this repository so you can inspect it, rebuild it from scratch, or author **your own story** end to end.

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

## Create Your Own Story (Full Source Pipeline)

Read **[stories/TEMPLATE.md](stories/TEMPLATE.md)** for the full guide. In short:

1. **Edit a story config** (copy [stories/nian-and-sha.json](stories/nian-and-sha.json) → `stories/my-story.json`) with your title, seal character, chapters, cloud explanations, glow colors, pacing, and references.
2. *(Optional)* **Author new ink-wash scenes & music** inside `xcm/v2/shots/`, `xcm/v2/characters/`, `xcm/v2/timeline.py`, and `xcm/v2/music/score.py`.
3. **Rebuild the entire website, assets, frames, video & score** with one command:

```sh
git clone -b story/nian-and-sha https://github.com/kaushalboii/tink.git
cd tink
uv sync --frozen

# Rebuild just HTML, SVG favicon, and webmanifest from story JSON:
uv run python scripts/build_story.py --story stories/nian-and-sha.json

# Also regenerate PNG favicons and og-preview.jpg:
uv run python scripts/build_story.py --story stories/nian-and-sha.json --render-assets

# Full end-to-end rebuild (86 plates + 3,342-frame 30 fps MP4 + 48 kHz orchestral score + site):
uv run python scripts/build_story.py --story stories/nian-and-sha.json --all

# Preview locally:
python3 -m http.server 8000 --directory docs
```

## Repository Structure

```text
stories/
  nian-and-sha.json        # Complete story config (chapters, pacing, clouds, credits)
  TEMPLATE.md              # Step-by-step guide to creating a new story
templates/
  cinema.html              # Reusable 3D scroll cinema HTML template
scripts/
  build_story.py           # One-command builder: story JSON → video + assets + site
xcm/                       # Complete procedural Python animation & audio engine
  engine/                  # Headless PySide6 Qt canvas, oblique nib brush, paper finish
  v2/
    shots/                 # U01–U12 procedural ink-wash scene modules
    characters/            # Parametric actors, 3D tangent head turn, rigs
    lettering/             # Procedural vector calligraphy & bilingual cues
    music/                 # Orchestral score (1,114 events) & NumPy/SciPy synth
    timeline.py            # Seekable integer frame clock (100–3442)
    render.py              # Content-addressed FFV1/MP4 stage renderer
    deliver.py             # Master mux & verification
tests/                     # Engine, lettering, sound, and V2 staging tests
docs/                      # Deployed GitHub Pages site
  index.html               # Generated 3D scroll cinema + fullscreen engine
  favicon.svg / *.png      # Generated 年 seal favicons & touch icons
  og-preview.jpg           # Generated 1200×630 Open Graph preview card
  site.webmanifest         # Generated web app manifest
  xcm/
    XCM-Ink-V2-Flow.mp4    # Continuous 30 fps BT.709 film + synthesized orchestra
    manifest.json          # Metadata for all 86 rendered plates
    frames/                # 86 exact 1280×540 WebP plates (U01–U13)
pyproject.toml / uv.lock   # Locked Python 3.11 environment
LICENSE                    # MIT license for this repository
UPSTREAM_XCM_INK_LICENSE   # MIT license for bundled xcm/ engine code
```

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

## References & Provenance

| Role | Source | Notes |
| --- | --- | --- |
| **Reference Engine & Animation Code** | [github.com/earthwalker17/xcm-ink](https://github.com/earthwalker17/xcm-ink) | Unofficial procedural animation study by `earthwalker17` (MIT software license, see [UPSTREAM_XCM_INK_LICENSE](UPSTREAM_XCM_INK_LICENSE)). Bundled under `xcm/` and `tests/` so this repo builds cleanly on its own. |
| **Published Study Film** | [Watch XCM Ink V2 on YouTube](https://youtu.be/H33EuMPOm30) | Publicly linked V2 study showcase from `xcm-ink/README.md`. |
| **Underlying Film & Story IP** | *Boonie Bears: The Hidden Protector* (《熊出没·年年有熊》) | © Fantawild Animation. Referenced via the [official short clip](https://www.bilibili.com/video/BV1Y3PXz8EB2/). No affiliation, sponsorship, or endorsement. |

## License

The [MIT License](LICENSE) covers the web presentation, story builder scripts, and original template in this repository. The bundled `xcm/` engine retains its upstream MIT license ([UPSTREAM_XCM_INK_LICENSE](UPSTREAM_XCM_INK_LICENSE)). Neither license grants rights to *Boonie Bears: The Hidden Protector*, its characters, artwork, or associated IP belonging to Fantawild Animation.
