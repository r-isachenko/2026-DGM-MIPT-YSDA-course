# Seminar 13 · Final course recap

55 slides covering the twelve seminars, prepared for MIPT / YSDA, Autumn 2026. No specific teaching date has been assigned.

## Artifacts

- `../seminar13.slides.html`: self-contained offline deck. Download it and open locally. Arrow keys navigate; **N** opens Russian speaker notes; click a figure to zoom.
- `../seminar13.ipynb`: matching 55-cell theory notebook, with embedded PNG/JPEG attachments and Russian speaker notes in cell metadata.
- `../seminar13_script.md`: slide-by-slide teaching notes with transitions and discussion answers.
- `slides.json`: shared structured content for both artifacts.
- `content.py`, `references.json`: editable slide content and citations.
- `visuals.py`: editable SVG diagrams and analytic illustrations (not model benchmarks).
- `render.cjs`, `base.css`, `design.css`: renderer following the recent seminar style.
- `raster.cjs`: PNG companions for notebook attachments.
- `build.py`: notebook, teaching script, coverage and attachment checks.
- `inventory.json`, `COVERAGE.md`: reviewed source notebooks and topic coverage.
- `../assets/sources.json`: source paths, cell numbers and SHA-256 hashes of reused figures.
- `validation.json`: notebook/source checks; `qa/report.json` and `qa/coverage.json` are produced by browser verification.

Images are reused from the course and cited papers; original pixels are retained. The selected MNIST comparison is the saved **200-step schedule** experiment. The portraits show two seeds, not a truncation sweep. No new GPU experiment has been run.

## Rebuild

Python dependencies: `numpy matplotlib pillow nbformat`. Node dependencies: `katex playwright`; Chrome/Chromium is required for verification and SVG rasterization. Set `NODE_MODULES_ROOT` to the absolute directory containing those installed packages and `CHROME_PATH` to the Chrome executable if different from the defaults in the scripts.

```sh
python source/content.py
python source/visuals.py
node source/raster.cjs
node source/render.cjs --verify
python source/build.py
```

Run from the `seminar13` directory. All authoring inputs and figures needed for this rebuild are included. `prepare_assets.py` is an optional provenance/extraction helper: it requires the original course notebooks and assets in the neighboring seminar folders, and is not required for a normal rebuild.

The deck is verified offline: all 55 slides render, images decode, formulas compile, navigation and notes work, discussion answers fit, and no content exceeds the slide bounds. Visual review also checks figure choice, captions and text/figure scale. In this revision, 53 of 55 slides contain an image, diagram or graph. The remaining two are the title and diagnostic comparison table.

This is a seminar recap, not a migration or revision of the lecture Slidev sources. Unrelated seminars, lecture PDFs and merged artifacts are outside its publication scope.
