# Creating a New 3D Scroll Cinema Story

You can create a brand-new **Nian & Sha-style** 3D scroll cinema from scratch using only this repository.

## Option A — Restory / Re-caption the existing scenes (minutes)

1. Copy `stories/nian-and-sha.json` to `stories/my-story.json`.
2. Edit:
   - `title`, `nativeTitle`, `subtitle`, `sealChar`, `description`
   - `chapters[]`: each entry controls `start`/`end` (seconds), `pos` (`pos-tl`/`pos-tr`/`pos-bl`/`pos-br`), `glow` (RGBA ambient halo), native line `zh`, and comic cloud explanation `text`
   - `pacing`: `scrollTrackVh`, `lerp`, `maxStep`, `wordRevealFraction`, tilt amplitudes
   - `references[]`: your own attributions and links
3. Regenerate the website, favicons, and OG preview card:
   ```sh
   uv run python scripts/build_story.py --story stories/my-story.json --render-assets
   ```
4. Preview locally:
   ```sh
   python3 -m http.server 8000 --directory docs
   ```

## Option B — Author completely new ink-wash scenes & music

1. Add a new shot module under `xcm/v2/shots/<my_scene>.py` exposing `draw(canvas, source_frame)`.
2. Reuse the engine helpers in `xcm/engine/`:
   - `canvas.py` — headless PySide6 CPU `QPainter` surface
   - `contour.py` — arc-length oblique nib brush (fringe, split hairs, wet-to-dry core)
   - `brush.py` — `ease()`, `key()`, `place()`, `wash()`, `glow()`, `twig()`, `bloom()`
   - `paper.py` — stationary multi-scale absorbent paper finish
3. Register the unit frame range inside `xcm/v2/timeline.py`.
4. Add or edit musical events inside `xcm/v2/music/score.py` (synthesized in `xcm/v2/music/studio.py` at 48 kHz stereo PCM).
5. Rebuild everything — frames, continuous 30 fps MP4, orchestral audio, favicons, OG preview, and `docs/index.html` — in one command:
   ```sh
   uv run python scripts/build_story.py --story stories/my-story.json --all
   ```

Check the generated website locally (including `?debug=1` for live pacing telemetry), then commit and push `docs/` to deploy on GitHub Pages.
