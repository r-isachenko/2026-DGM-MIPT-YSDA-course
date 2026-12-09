"""Editable SVG teaching schematics for Seminar 12 (rasterised by raster.cjs).

Shapes and numbers follow the cited papers / official repositories; they are schematics,
not reproductions of the authors' figures.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1] / 'assets'
C = {'ink': '#18394b', 'blue': '#227aa3', 'green': '#36866d', 'gold': '#ba7c23', 'red': '#b4483c', 'line': '#8ba3af', 'muted': '#58707d'}
FILL = {'blue': '#eef6fa', 'green': '#edf6f1', 'gold': '#fff6e8', 'red': '#fbeeec', 'grey': '#f3f6f8'}
NAMES = []


def doc(items, h=640):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}">'
            '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
            '<path d="M0 0L10 5L0 10" fill="#8ba3af"/></marker></defs>'
            f'<rect width="1000" height="{h}" fill="white"/>' + ''.join(items) + '</svg>')


def text(x, y, s, size=26, color='ink', weight=400, anchor='middle'):
    return (f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{C.get(color, color)}">{escape(s)}</text>')


def box(x, y, w, h, title, sub='', color='blue', size=27, subsize=22):
    stroke = C[color] if color in C else C['line']
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{FILL[color]}" stroke="{stroke}" stroke-width="2"/>'
    if sub:
        out += text(x + w / 2, y + h / 2 - 6, title, size, color if color in C else 'ink', 600)
        out += text(x + w / 2, y + h / 2 + 24, sub, subsize)
    else:
        out += text(x + w / 2, y + h / 2 + 9, title, size, color if color in C else 'ink', 600)
    return out


def arrow(x, y, xx, yy):
    return f'<path d="M{x} {y}L{xx} {yy}" fill="none" stroke="#8ba3af" stroke-width="3" marker-end="url(#a)"/>'


def path(d):
    return f'<path d="{d}" fill="none" stroke="#8ba3af" stroke-width="3" marker-end="url(#a)"/>'


def rect(x, y, w, h, fill, stroke='#ffffff', sw=1.5, rx=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def save(name, items, h=640):
    NAMES.append(name)
    (ROOT / f'{name}.svg').write_text(doc(items, h))


# --------------------------------------------------------------------------- causal 3D VAE
items = [text(30, 42, 'Pixels: 1 + 4k frames', 28, weight=600, anchor='start')]
x = 30
cols = ['#cfe3ee'] + ['#e7d2b0'] * 4 + ['#cde5d8'] * 4 + ['#d9d2e9'] * 4
for j, c in enumerate(cols):
    items.append(rect(x, 70, 52, 70, c, '#ffffff', 2, 4))
    x += 56 + (14 if j in (0, 4, 8) else 0)
items.append(text(x + 10, 115, '…', 34, anchor='start'))
items += [text(57, 170, 'frame 0', 20, 'muted'), text(205, 170, 'frames 1–4', 20, 'muted'), text(433, 170, 'frames 5–8', 20, 'muted'), text(661, 170, 'frames 9–12', 20, 'muted')]
items += [box(30, 205, 940, 92, 'Causal 3D encoder', 'temporal ×4 · spatial ×8 × 8 · convolutions see only current and past frames', 'blue', 27, 21)]
items += [arrow(500, 300, 500, 345), text(30, 385, 'Latent: 1 + k frames', 28, weight=600, anchor='start')]
for j, (xx, c) in enumerate([(60, '#cfe3ee'), (230, '#e7d2b0'), (458, '#cde5d8'), (686, '#d9d2e9')]):
    items.append(rect(xx, 405, 60, 60, c, '#ffffff', 2, 4))
    items.append(text(xx + 30, 492, f'z{j}', 22, 'muted'))
items.append(text(800, 445, '…', 34, anchor='start'))
items += [box(30, 520, 455, 100, 'Wan 2.1, 832 × 480', '81 frames → 21 × 60 × 104 × 16', 'green', 25, 21),
          box(515, 520, 455, 100, 'LTX-Video', 'temporal ×8 · spatial ×32 × 32 · 128 ch', 'gold', 25, 21)]
save('vae3d', items)

# --------------------------------------------------------------------------- spacetime tokens and 3D RoPE
items = [text(500, 40, 'From a video latent to one token sequence', 29, weight=600)]
for d in range(4):  # stacked latent frames
    items.append(rect(60 + d * 18, 80 + d * 18, 220, 150, ['#cfe3ee', '#e7d2b0', '#cde5d8', '#d9d2e9'][d], '#8ba3af', 1.5, 4))
gx, gy = 114, 134
for i in range(1, 4):
    items.append(f'<line x1="{gx + i * 55}" y1="{gy}" x2="{gx + i * 55}" y2="{gy + 150}" stroke="white" stroke-width="2"/>')
for i in range(1, 3):
    items.append(f'<line x1="{gx}" y1="{gy + i * 50}" x2="{gx + 220}" y2="{gy + i * 50}" stroke="white" stroke-width="2"/>')
items += [text(170, 320, 'T′ × H′ × W′ × 16 latent', 22, 'muted'), text(170, 348, 'cut into 1 × 2 × 2 patches', 22, 'muted')]
items += [arrow(355, 200, 425, 200)]
for k in range(9):
    items.append(rect(440 + k * 58, 170, 50, 60, ['#cfe3ee', '#cfe3ee', '#cfe3ee', '#e7d2b0', '#e7d2b0', '#e7d2b0', '#cde5d8', '#cde5d8', '#cde5d8'][k], '#8ba3af', 1.5, 4))
items += [text(700, 265, 'N = T′ · H′/2 · W′/2 tokens · 64-dim patch → linear', 22, 'muted'),
          text(700, 300, 'Wan 2.1, 480p, 81 frames: 21 · 30 · 52 = 32 760 tokens', 22, 'ink', 600)]
items += [text(30, 400, '3D RoPE: split every attention head into three coordinate groups', 26, weight=600, anchor='start')]
segs = [(30, 330, 'blue', 'time index f'), (365, 300, 'green', 'row h'), (670, 300, 'gold', 'column w')]
for x0, w, c, lab in segs:
    items.append(f'<rect x="{x0}" y="425" width="{w}" height="70" rx="6" fill="{FILL[c]}" stroke="{C[c]}" stroke-width="2"/>')
    items.append(text(x0 + w / 2, 468, lab, 25, c, 600))
items += [text(500, 545, 'Each group rotates by its own coordinate, so q·k depends on Δf, Δh, Δw.', 23),
          text(500, 585, 'Same mechanism as the 2D position IDs in FLUX, plus a time axis.', 23, 'muted')]
save('spacetime', items)

# --------------------------------------------------------------------------- Wan block
items = [box(30, 25, 300, 90, 'Noisy video tokens', 'x_t, 3D RoPE ids'), box(350, 25, 300, 90, 'Time t', 'shared MLP → 6 modulations', 'gold'),
         box(670, 25, 300, 90, 'Prompt', 'umT5 → text tokens', 'green')]
items += [arrow(180, 120, 180, 160), path('M500 120V140H600V160')]
items += [box(30, 168, 660, 90, 'Self-attention over all video tokens', 'full 3D attention · scale / shift / gate from t', 'blue', 26, 21)]
items += [arrow(360, 262, 360, 300), path('M940 120V350H700')]
items += [box(30, 305, 660, 90, 'Cross-attention: video queries, text keys', 'text never enters the token sequence', 'green', 26, 21)]
items += [arrow(360, 400, 360, 438)]
items += [box(30, 443, 660, 90, 'Feed-forward network', 'scale / shift / gate from t', 'blue', 26, 21)]
items += [text(810, 215, '× L blocks', 30, 'ink', 600), text(810, 255, '30 in 1.3B,', 22, 'muted'), text(810, 285, '40 in 14B', 22, 'muted')]
items += [arrow(360, 537, 360, 568), text(360, 610, 'Unpatchify → velocity v_θ(x_t, t, c) for every latent voxel', 23, 'ink', 600)]
save('wan_block', items)

# --------------------------------------------------------------------------- image-to-video conditioning
items = [text(500, 40, 'Wan image-to-video: what the denoiser receives', 29, weight=600)]
items += [box(30, 75, 290, 100, 'Noisy video latent', '16 channels', 'blue'),
          box(355, 75, 290, 100, 'Conditioning latent', 'VAE(first frame, zeros)', 'green'),
          box(680, 75, 290, 100, 'Mask', '4 ch · which frames are given', 'gold', 27, 21)]
items += [arrow(175, 180, 175, 230), arrow(500, 180, 500, 230), arrow(825, 180, 825, 230)]
items += [box(30, 240, 940, 85, 'Concatenate along channels: 16 + 16 + 4 = 36 input channels', '', 'grey', 26)]
items += [arrow(500, 330, 500, 375)]
items += [box(30, 385, 600, 100, 'Video DiT', 'self-attention over all frames', 'blue'),
          box(670, 385, 300, 100, 'CLIP image tokens', 'extra cross-attention', 'green', 26, 20), arrow(668, 435, 636, 435)]
items += [text(500, 545, 'Frame 0 is copied in as clean evidence; the model fills in the motion.', 24),
          text(500, 585, 'Text still enters through the text cross-attention of every block.', 22, 'muted')]
save('i2v', items)

# --------------------------------------------------------------------------- Wan 2.2 experts
items = [text(500, 40, 'Wan 2.2 A14B: two experts split the noise range', 29, weight=600)]
items += [f'<rect x="60" y="90" width="880" height="34" rx="6" fill="url(#g)"/>',
          '<defs><linearGradient id="g"><stop offset="0" stop-color="#2b3e4c"/><stop offset="1" stop-color="#f3f6f8"/></linearGradient></defs>',
          text(60, 150, 't = 1 · pure noise', 21, 'muted', anchor='start'), text(940, 150, 't = 0 · clean', 21, 'muted', anchor='end'),
          '<line x1="520" y1="78" x2="520" y2="190" stroke="#b4483c" stroke-width="3" stroke-dasharray="7 6"/>',
          text(520, 215, 'switch at a fixed SNR threshold', 21, 'red', 600)]
items += [box(60, 250, 420, 120, 'High-noise expert', '14B · layout, motion, composition', 'blue', 27, 21),
          box(560, 250, 380, 120, 'Low-noise expert', '14B · detail, texture', 'green', 27, 21)]
items += [text(500, 440, '27B parameters in total, but each denoiser call runs one 14B expert.', 24, 'ink', 600),
          text(500, 485, 'Same idea as the SDXL base + refiner pair, inside one sampling loop.', 23),
          text(500, 530, 'The sampler grid decides how many calls each expert receives.', 23, 'muted')]
save('wan22', items)

# --------------------------------------------------------------------------- CausVid
items = [box(30, 30, 430, 120, 'Teacher', 'bidirectional video DiT · ~50 steps', 'blue', 28, 21),
         box(540, 30, 430, 120, 'Student', 'frame-causal attention · 4 steps', 'green', 28, 21)]
items += [arrow(465, 90, 535, 90), text(500, 185, '① regress on teacher ODE pairs   ② DMD: match the teacher distribution', 22, 'gold', 600)]
items += [text(30, 250, 'Generation with the student: chunk after chunk', 26, weight=600, anchor='start')]
for k in range(5):
    x0 = 30 + k * 190
    items.append(box(x0, 280, 165, 90, f'chunk {k + 1}', '4 denoiser calls', 'green' if k < 4 else 'grey', 24, 19))
    if k < 4:
        items.append(arrow(x0 + 168, 325, x0 + 187, 325))
items += [box(30, 410, 940, 80, 'KV cache: clean earlier chunks are attended to, never recomputed', '', 'gold', 24)]
items += [text(500, 545, 'Latency is set by one chunk, not by the whole clip.', 24, 'ink', 600),
          text(500, 585, 'The bidirectional teacher is only needed during training.', 22, 'muted')]
save('causvid', items)

# --------------------------------------------------------------------------- Self Forcing
items = [text(30, 40, 'Teacher forcing (training)', 27, 'blue', 600, 'start')]
for k in range(4):
    items.append(box(30 + k * 120, 60, 105, 70, f'GT {k + 1}', '', 'blue', 22))
items += [arrow(515, 95, 560, 95), box(570, 60, 160, 70, 'predict 5', '', 'gold', 23)]
items += [text(30, 190, 'Inference', 27, 'red', 600, 'start')]
for k in range(4):
    items.append(box(30 + k * 120, 210, 105, 70, f'gen {k + 1}', '', 'red', 22))
items += [arrow(515, 245, 560, 245), box(570, 210, 160, 70, 'predict 5', '', 'gold', 23),
          text(860, 230, 'context never', 21, 'red'), text(860, 258, 'seen in training', 21, 'red')]
items += ['<line x1="30" y1="320" x2="970" y2="320" stroke="#cddce3" stroke-width="2"/>']
items += [text(30, 370, 'Self Forcing (training)', 27, 'green', 600, 'start')]
for k in range(5):
    items.append(box(30 + k * 120, 390, 105, 70, f'gen {k + 1}', '', 'green', 22))
    if k < 4:
        items.append(arrow(30 + k * 120 + 105, 425, 30 + k * 120 + 118, 425))
items += [box(650, 390, 320, 70, 'loss on the whole clip', '', 'gold', 23)]
items += [text(500, 520, 'Roll out with the KV cache exactly as at test time, then score the rollout', 23, 'ink', 600),
          text(500, 560, 'with a distribution-level loss (DMD, SiD or GAN).', 23),
          text(500, 600, 'Gradients pass only through the last denoising step of each frame.', 21, 'muted')]
save('self_forcing', items)

# --------------------------------------------------------------------------- sampling cost of one video
items = [text(500, 40, 'Cost of one generated video', 30, weight=600)]
items += [box(30, 80, 280, 110, 'Sampler steps', '30–50 calls', 'blue'), text(345, 145, '×', 40, 'ink', 600),
          box(380, 80, 260, 110, 'CFG', '×2: cond + uncond', 'gold'), text(675, 145, '×', 40, 'ink', 600),
          box(710, 80, 260, 110, 'One call', '32 760 tokens, full 3D', 'green', 27, 21)]
items += [arrow(500, 200, 500, 250)]
items += [box(30, 260, 940, 90, '≈ 100 transformer passes over 33k tokens for a 5-second 480p clip', '', 'grey', 25)]
items += [text(30, 420, 'Levers:', 27, 'ink', 600, 'start'),
          text(160, 420, 'better solver and grid  →  fewer steps', 24, 'blue', anchor='start'),
          text(160, 465, 'guidance distillation  →  one call per step', 24, 'gold', anchor='start'),
          text(160, 510, 'step distillation (CausVid, DMD)  →  4 steps', 24, 'green', anchor='start'),
          text(160, 555, 'caching between steps  →  skip some calls', 24, 'muted', anchor='start')]
save('video_cost', items)

print('diagrams:', ' '.join(NAMES))
