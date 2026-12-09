# Seminar 12 authoring

- Deck: 30 main slides + 1 appendix slide, 86 planned minutes of a 100-minute seminar.
- `toy.py`: exact Gaussian-mixture denoiser, Karras / uniform / log grids, Euler, Heun, DPM-Solver++ 2M and Euler ancestral.
- `plots.py`: every measured figure (toy solvers, schedules, guidance, shift, caching) plus arithmetic plots (token counts, attention masks). Writes `numbers.json`, which the slide text quotes.
- `diagrams.py` / `raster.cjs`: editable SVG schematics for the video part, rasterised to 2× PNG.
- `content.py`: slide content (English), speaker notes (Russian), references; same schema as Seminar 11.
- `practice.py`: CPU cells (executed during the build) and opt-in Colab GPU experiments (SD 1.5 schedulers, Wan 2.1 T2V 1.3B).
- `build.py`: writes `slides.json` and the self-contained notebook with embedded figures.
- `render.cjs`: self-contained HTML (embedded KaTeX fonts and images), copied from Seminar 11; `--verify` renders QA screenshots to `qa/` and checks overflow, notes, zoom and the equation dialogs.
- `script.py`: Russian teaching script `../seminar12_script.md`.
- `design.css`: Seminar 11 layout system plus a few Seminar 12 additions at the end.

Build from this folder (Python needs numpy, matplotlib, Pillow):

```sh
python3 plots.py
python3 diagrams.py
/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node raster.cjs
python3 build.py --notebook
python3 script.py
/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node render.cjs --verify
```

All figures are generated here; no paper figures are embedded (see `../assets/sources.json`). Toy plots are explicitly measurements on an exact 2D model, not on image or video models. GPU experiments are not precomputed.
