# Seminar 12 authoring

- Deck: video diffusion only, six parts in 90 minutes — map, tokens and compression, from image models to video, video transformers (Wan, HunyuanVideo, CogVideoX, LTX-Video, VACE, Wan 2.2 / HunyuanVideo 1.5), sampling and cost, streaming and long video. `content.py` asserts 34 slides and at most 90 planned minutes of the 100-minute seminar.
- `archive/ode_part.py`: the former ODE-sampler slides (not built); `archive/practice_with_ode.py`: the practice before the video-only rework. `plots_ode.py`, `numbers_ode.json` and `../assets/ode_*.png` belong to that part and are kept for reuse; the build does not run them.
- `toy.py`: exact Gaussian-mixture denoiser and solvers; used by `plots.py` and by the optional appendix of the notebook.
- `plots.py`: arithmetic plots of the video part (token counts, attention masks, resolution shift). Writes `numbers.json`.
- `diagrams.py`: our SVG schematics (`../assets/diagrams/*.svg`: timeline, pipeline, clip cost / sampling loop, training recipe, text injection, fewer calls, 1 + 4k frames, streaming timeline); `raster.cjs` rasterises them to PNG with headless Chrome. Each is labelled as our schematic on its slide.
- `../assets/papers/`: original figures from the cited papers, READMEs and blogs; provenance, download URL and SHA-256 in `../assets/sources.json`. Every slide that shows one has a visible caption and a source link.
- `../assets/videos/`: demo clips referenced by relative path from the HTML (keep the folder next to `seminar12.slides.html`); provenance in `../assets/sources.json`.
- `content.py`: slide content (English), speaker notes (Russian), references; same schema as Seminar 11, plus `extras` (paper figures ⤢ or videos ▶ opened from footer links) and `strip` (an image under a gallery).
- `practice.py`: CPU cells (executed during the build: tokens, clip cost, attention cost, KV cache), the opt-in Wan 2.1 GPU experiment, and an optional appendix with the solver cells.
- `build.py`: writes `slides.json` and the notebook with embedded figures (videos become links).
- `render.cjs`: HTML deck with embedded KaTeX fonts and images; `--verify` renders QA screenshots to `qa/` and checks overflow, notes, zoom, videos, footer extras and the equation dialogs.
- `script.py`: Russian teaching script `../seminar12_script.md`.
- `design.css`: Seminar 11 layout system plus Seminar 12 additions at the end.

Build from this folder (Python needs numpy, matplotlib, Pillow):

```sh
python3 plots.py
python3 diagrams.py
node raster.cjs
python3 build.py --notebook
python3 script.py
/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node render.cjs --verify
```

GPU experiments are not precomputed.
