# Seminar 12 authoring

- Deck: three parts — sampling as solving an ODE (toy measurements), video architectures (original paper figures), streaming video (CausVid, Self Forcing). `content.py` asserts the planned minutes stay within 90 of the 100-minute seminar.
- `toy.py`: exact Gaussian-mixture denoiser, Karras / uniform / log grids, Euler, Heun, DPM-Solver++ 2M and Euler ancestral.
- `plots_ode.py`: figures of the ODE part (`ode_*.png`), all measured on the exact toy denoiser. Writes `numbers_ode.json`, which the speaker notes quote.
- `diagrams.py`: our SVG schematics (`../assets/diagrams/*.svg`: timeline, clip cost, training recipe, text injection, streaming timeline); `raster.cjs` rasterises them to PNG with headless Chrome. Each is labelled "our schematic" on its slide.
- `plots.py`: arithmetic plots of the video part (token counts, attention masks, resolution shift). Writes `numbers.json`.
- `../assets/papers/`: original architecture figures from the cited papers and repositories; provenance, download URL and SHA-256 in `../assets/sources.json`. Every slide that shows one has a visible caption and a source link.
- `../assets/videos/`: short demo clips referenced by relative path from the HTML (keep the folder next to `seminar12.slides.html`); provenance in `../assets/sources.json`.
- `content.py`: slide content (English), speaker notes (Russian), references; same schema as Seminar 11, plus `extras` (paper figures opened from footer links) and `strip` (an image under a gallery).
- `practice.py`: CPU cells (executed during the build) and opt-in Colab GPU experiments (SD 1.5 schedulers, Wan 2.1 T2V 1.3B).
- `build.py`: writes `slides.json` and the notebook with embedded figures (videos become links).
- `render.cjs`: HTML deck with embedded KaTeX fonts and images; `--verify` renders QA screenshots to `qa/` and checks overflow, notes, zoom, videos and the equation dialogs.
- `script.py`: Russian teaching script `../seminar12_script.md`.
- `design.css`: Seminar 11 layout system plus Seminar 12 additions at the end.

Build from this folder (Python needs numpy, matplotlib, Pillow):

```sh
python3 plots_ode.py
python3 plots.py
python3 diagrams.py
node raster.cjs
python3 build.py --notebook
python3 script.py
/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node render.cjs --verify
```

Toy plots are measurements on an exact 2D model, not on image or video models. GPU experiments are not precomputed.
