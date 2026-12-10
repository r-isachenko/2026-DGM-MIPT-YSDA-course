"""Editable SVG teaching schematics for Seminar 12 (rasterised to PNG by raster.cjs).

These are our own schematics that summarise several papers at once; every slide that shows
one also cites the papers it summarises. Original paper figures live in assets/papers/.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'diagrams'
OUT.mkdir(exist_ok=True)
C = {'ink': '#173047', 'blue': '#227aa3', 'green': '#36866d', 'gold': '#ba7c23', 'red': '#b4483c',
     'grey': '#7d909b', 'line': '#8ba3af', 'muted': '#58707d'}
FILL = {'blue': '#eaf4f9', 'green': '#e9f5ef', 'gold': '#fdf3e3', 'red': '#fbecea', 'grey': '#f1f4f6', 'white': '#ffffff'}
TOK = {'video': '#e8c88e', 'text': '#9fd1b8'}


def svg(w, h, items):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            '<defs>'
            + ''.join(f'<marker id="a-{k}" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
                      f'<path d="M0 0L10 5L0 10z" fill="{v}"/></marker>' for k, v in C.items())
            + f'</defs><rect width="{w}" height="{h}" fill="white"/>' + ''.join(items) + '</svg>')


def T(x, y, s, size=28, color='ink', weight=400, anchor='middle', italic=False):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{C.get(color, color)}"{st}>{escape(s)}</text>')


def TR(x, y, markup, size=28, color='ink', weight=400, anchor='middle'):
    return (f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{C.get(color, color)}">{markup}</text>')


def R(x, y, w, h, color='blue', fill=None, sw=2.5, dash=False, rx=10):
    d = ' stroke-dasharray="10 7"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or FILL.get(color, "white")}" '
            f'stroke="{C.get(color, color)}" stroke-width="{sw}"{d}/>')


def box(x, y, w, h, title, sub=None, color='blue', size=28, subsize=24, fill=None, dash=False):
    out = R(x, y, w, h, color, fill, dash=dash)
    lines = [sub] if isinstance(sub, str) else (sub or [])
    total = size + sum(subsize + 8 for _ in lines)
    y0 = y + h / 2 - total / 2 + size * 0.82
    out += T(x + w / 2, y0, title, size, color, 700)
    for j, s in enumerate(lines):
        out += T(x + w / 2, y0 + (j + 1) * (subsize + 8), s, subsize, 'ink')
    return out


def A(x1, y1, x2, y2, color='line', sw=3, dash=False):
    d = ' stroke-dasharray="8 6"' if dash else ''
    return (f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{C[color]}" stroke-width="{sw}"{d} '
            f'marker-end="url(#a-{color})"/>')


def P(d, color='line', sw=3, dash=False, arrow=True):
    da = ' stroke-dasharray="8 6"' if dash else ''
    m = f' marker-end="url(#a-{color})"' if arrow else ''
    return f'<path d="{d}" fill="none" stroke="{C[color]}" stroke-width="{sw}"{da}{m}/>'


def tokens(x, y, kinds, s=26, gap=5):
    return ''.join(f'<rect x="{x + j * (s + gap)}" y="{y}" width="{s}" height="{s}" rx="4" fill="{TOK[k]}" '
                   f'stroke="white" stroke-width="1.5"/>' for j, k in enumerate(kinds))


def lock(x, y, color='grey'):
    c = C[color]
    return (f'<path d="M{x + 5} {y + 12}v-5a8 8 0 0 1 16 0v5" fill="none" stroke="{c}" stroke-width="3"/>'
            f'<rect x="{x}" y="{y + 11}" width="26" height="20" rx="3" fill="{c}"/>')


def save(name, w, h, items):
    (OUT / f'{name}.svg').write_text(svg(w, h, items))
    print('wrote', name)


# ------------------------------------------------------------------ 1 · timeline of video models
def timeline():
    """One axis, colour = family; labels on four rows so nothing overlaps."""
    X = lambda d: 330 + (d - 2022) * 160 if d <= 2024 else 650 + (d - 2024) * 413
    ax = 100
    fam = {'grey': 'U-Net + temporal layers', 'blue': 'Full 3D transformer', 'red': 'Streaming, long video'}
    events = [(2022.27, 'VDM', 'grey', 'u1', 0), (2023.27, 'Video LDM', 'grey', 'd1', 0), (2023.53, 'AnimateDiff', 'grey', 'u1', -18),
              (2023.88, 'SVD', 'grey', 'd1', 0), (2024.12, 'Sora report', 'blue', 'u1', 18), (2024.53, 'Diffusion Forcing', 'red', 'u2', -40),
              (2024.6, 'CogVideoX', 'blue', 'u1', 8), (2024.92, 'HunyuanVideo', 'blue', 'u2', 30), (2024.95, 'CausVid', 'red', 'd1', -50),
              (2025.0, 'LTX-Video', 'blue', 'd2', 40), (2025.15, 'Wan 2.1', 'blue', 'u1', 4), (2025.3, 'FramePack', 'red', 'd1', 0),
              (2025.45, 'Self Forcing', 'red', 'd2', -14), (2025.57, 'Wan 2.2', 'blue', 'u1', 0), (2025.6, 'Genie 3', 'red', 'd1', 20),
              (2025.8, 'Krea Realtime', 'red', 'd2', 14), (2025.88, 'HunyuanVideo 1.5', 'blue', 'u2', -60)]
    items = []
    for j, (c, name) in enumerate(fam.items()):
        y = 52 + j * 46
        items += [f'<circle cx="16" cy="{y - 8}" r="9" fill="{C[c]}"/>', T(34, y, name, 22, c, 700, 'start')]
    for year in range(2022, 2026):
        x = X(year)
        items += [f'<line x1="{x}" y1="26" x2="{x}" y2="178" stroke="#e2e9ed" stroke-width="2"/>', T(x + 5, 20, str(year), 18, 'muted', 400, 'start')]
    items.append(f'<line x1="340" y1="{ax}" x2="1490" y2="{ax}" stroke="#9fb1bb" stroke-width="3"/>')
    rows = {'u1': ax - 20, 'u2': ax - 50, 'd1': ax + 40, 'd2': ax + 70}
    for d, label, c, row, dx in events:
        x = X(d)
        y = rows[row]
        if row in ('u2', 'd2'):
            y_end = y + 6 if row == 'u2' else y - 20
            items.append(f'<line x1="{x}" y1="{ax}" x2="{x + dx}" y2="{y_end}" stroke="{C[c]}" stroke-width="1.5" opacity=".6"/>')
        items.append(f'<circle cx="{x}" cy="{ax}" r="8" fill="{C[c]}" stroke="white" stroke-width="2"/>')
        items.append(T(x + dx, y, label, 22, c, 700))
    save('timeline', 1500, 182, items)


def pipeline():
    """Five parts of every latent video model; what runs once and what runs every step."""
    items = []
    y, h = 150, 120
    items.append(box(20, y, 150, h, 'Video', ['81 frames', '480 × 832'], 'grey', 26, 20))
    items.append(A(170, y + h / 2, 206, y + h / 2))
    items.append(box(210, y, 230, h, 'Causal 3D VAE', 'encoder', 'green', 26, 22))
    items.append(A(440, y + h / 2, 476, y + h / 2))
    items.append(box(480, y, 180, h, 'Patchify', '1 × 2 × 2', 'grey', 26, 22))
    items.append(A(660, y + h / 2, 696, y + h / 2))
    items.append(R(700, 112, 340, 196, 'blue', FILL['white'], dash=True))
    items.append(box(725, y, 290, h - 10, 'Video transformer', 'predicts the velocity', 'blue', 27, 21))
    items.append(T(870, 296, '× steps (× 2 with CFG)', 21, 'blue', 700))
    items.append(box(740, 8, 260, 72, 'Condition', 'text · image · control', 'gold', 24, 19))
    items.append(A(870, 80, 870, 146, 'gold'))
    items.append(A(1040, y + h / 2, 1076, y + h / 2))
    items.append(box(1080, y, 220, h, 'Causal 3D VAE', 'decoder', 'green', 26, 22))
    items.append(A(1300, y + h / 2, 1336, y + h / 2))
    items.append(box(1340, y, 140, h, 'Video', 'pixels', 'grey', 26, 20))
    items.append(T(325, 304, 'latent 21 × 60 × 104 × 16', 19, 'muted'))
    items.append(T(570, 304, '32 760 tokens', 19, 'muted'))
    items.append(T(325, 330, 'training data, input frames', 17, 'muted', 400, 'middle', True))
    items.append(A(760, 372, 760, 312, 'line'))
    items.append(T(770, 392, 'noise: start of sampling', 19, 'muted', 400, 'start'))
    lx = 40
    for c, label, dash in [('green', 'runs once', False), ('blue', 'runs every sampling step', True), ('gold', 'conditioning', False)]:
        items.append(R(lx, 410, 34, 22, c, dash=dash, rx=5))
        items.append(T(lx + 44, 428, label, 20, c, 700, 'start'))
        lx += 330
    items.append(T(1480, 428, 'numbers: Wan 2.1, 480p', 17, 'muted', 400, 'end', True))
    save('pipeline', 1500, 442, items)


def vae_blocks():
    """Left: what a causal block is (time axis). Right: the Wan-VAE encoder as causal blocks + downsampling.
    After the Wan 2.1 code (wan/modules/vae.py: CausalConv3d pads 2 past frames, none in the future)."""
    items = []
    # ---------- left panel: causal convolution on the time axis
    items.append(T(20, 40, 'A causal block looks only back in time', 27, 'ink', 700, 'start'))
    fs, step, x0 = 62, 76, 250
    rows = [
        ('Ordinary 3D conv', 'red', ['t−2', 't−1', 't', 't+1', 't+2'], (1, 3), 2, 't', ['uses t + 1:', 'the future leaks']),
        ('Causal 3D conv', 'green', ['t−2', 't−1', 't', 't+1', 't+2'], (0, 2), 2, 't', ['only past', 'and present']),
        ('First frame', 'green', ['pad', 'pad', '0', '1', '2'], (0, 2), 2, '0', ['sees only itself:', 'an image = 1 frame']),
    ]
    for r, (label, col, frames, (k0, k1), out_at, out_lab, note) in enumerate(rows):
        y = 78 + r * 150
        items.append(T(20, y + 40, label, 22, col if r < 2 else 'ink', 700, 'start'))
        for k, f in enumerate(frames):
            pad = f == 'pad'
            future = (r < 2 and k > 2)
            items.append(R(x0 + k * step, y, fs, fs, 'grey', 'white' if pad else FILL['grey'] if not future else FILL['red'] if r == 0 else 'white',
                           2, dash=pad or (future and r == 1), rx=6))
            items.append(T(x0 + k * step + fs / 2, y + 38, 'zero' if pad else f, 17 if pad else 20, 'grey' if pad else 'ink', 400, 'middle', pad))
        # kernel window
        items.append(R(x0 + k0 * step - 7, y - 7, (k1 - k0) * step + fs + 14, fs + 14, col, 'none', 3.5, rx=10))
        # arrow to output
        cx = x0 + out_at * step + fs / 2
        items.append(A(cx, y + fs + 8, cx, y + fs + 26, col, 2.5))
        items.append(R(cx - 40, y + fs + 28, 80, 30, col, FILL[col], 2, rx=6))
        items.append(T(cx, y + fs + 49, 'out ' + out_lab, 17, 'ink'))
        for j, l in enumerate(note):
            items.append(T(x0 + 5 * step + 10, y + 26 + j * 28, l, 20, col, 700, 'start'))
    items.append(T(20, 528, 'Kernel 3 in time = frame + 2 neighbours. Causal: both on the past side; zeros before frame 0.', 18, 'muted', 400, 'start', True))
    # ---------- right panel: encoder
    X, W = 900, 580
    items.append(T(X, 40, 'Encoder = causal blocks + downsampling', 27, 'ink', 700, 'start'))
    stages = [
        ('Video', None, 'grey', '81 × 480 × 832 × 3'),
        ('causal Res blocks', ('space ÷ 2', 'blue'), 'green', '81 × 240 × 416'),
        ('causal Res blocks', ('space & time ÷ 2', 'gold'), 'green', '41 × 120 × 208'),
        ('causal Res blocks', ('space & time ÷ 2', 'gold'), 'green', '21 × 60 × 104'),
        ('attention inside frames', ('→ 16 channels', 'green'), 'red', '21 × 60 × 104 × 16'),
    ]
    for j, (name, chip, col, shape) in enumerate(stages):
        y = 66 + j * 86
        items.append(R(X, y, 300, 58, col, FILL[col], 2.5, rx=8))
        items.append(T(X + 150, y + 37, name, 21, col, 700))
        if chip:
            items.append(R(X + 310, y + 8, 150 if len(chip[0]) < 12 else 178, 42, chip[1], FILL[chip[1]], 2, rx=8))
            items.append(T(X + 310 + (75 if len(chip[0]) < 12 else 89), y + 36, chip[0], 18, chip[1], 700))
        items.append(T(X + 166, y + 80, shape, 18, 'muted', 400, 'start'))
        if j < len(stages) - 1:
            items.append(A(X + 150, y + 60, X + 150, y + 84, 'line', 2.5))
    items.append(T(X, 528, 'Res block = 2 causal convs + skip. Time: 81 → 41 → 21 frames.', 18, 'muted', 400, 'start', True))
    items.append(P('M870 20L870 535', 'line', 1.5, True, False))
    save('vae_blocks', 1500, 545, items)


def fewer_calls():
    """Transformer calls per clip: CFG, guidance distillation, step distillation."""
    items = []
    base, scale, w = 470, 2.9, 170
    cols = [(110, 100, '100', '50 steps × 2', 'Wan 2.1 with CFG', 'red'),
            (430, 50, '50', '50 steps × 1', 'guidance distilled', 'gold'),
            (750, 8, '4–12', '4–12 steps × 1', 'step distilled', 'green')]
    for x, v, big, sub, label, c in cols:
        hgt = v * scale
        items.append(R(x, base - hgt, w, hgt, c, rx=6))
        items.append(T(x + w / 2, base - hgt - 46, big, 40, c, 700))
        items.append(T(x + w / 2, base - hgt - 14, sub, 21, 'ink'))
        items.append(T(x + w / 2, base + 36, label, 22, c, 700))
    items.append(f'<line x1="60" y1="{base}" x2="980" y2="{base}" stroke="#9fb1bb" stroke-width="3"/>')
    items.append(P('M300 230 Q365 200 425 310', 'gold'))
    items.append(T(372, 196, '÷ 2', 26, 'gold', 700))
    items.append(P('M620 370 Q690 340 745 430', 'green'))
    items.append(T(688, 334, '÷ 4–12', 26, 'green', 700))
    items.append(T(980, 40, 'Transformer calls per clip', 26, 'muted', 700, 'end'))
    items.append(T(500, 552, 'HunyuanVideo: about 1.9× faster without the second call. Distilled LTX-Video: ≤ 8 steps; HunyuanVideo 1.5: 8 or 12.', 18, 'muted'))
    save('fewer_calls', 1000, 570, items)


def frames_1p4k():
    """Causal VAE frame grouping: 1 + 4k pixel frames → 1 + k latent frames."""
    items = []
    s, g = 22, 4
    x = 60
    groups = [1, 4, 4, 4, None, 4]
    centres = []
    for j, n in enumerate(groups):
        if n is None:
            items.append(T(x + 22, 92, '…', 34, 'muted', 700))
            centres.append(None)
            x += 60
            continue
        x0 = x
        for k in range(n):
            items.append(f'<rect x="{x}" y="70" width="{s}" height="{s * 1.4}" rx="3" fill="{FILL["gold"] if j else FILL["red"]}" stroke="{C["gold"] if j else C["red"]}" stroke-width="2"/>')
            x += s + g
        centres.append((x0 + x - g) / 2)
        x += 26
    lat = ['0', '1', '2', '3', None, '20']
    for j, c in enumerate(centres):
        if c is None:
            items.append(T(c or 0, 0, '', 1))
            continue
        items.append(A(c, 108, c, 168, 'line', 2.5))
        items.append(f'<rect x="{c - 22}" y="172" width="44" height="44" rx="6" fill="{FILL["blue"]}" stroke="{C["blue"]}" stroke-width="2.5"/>')
        items.append(T(c, 203, lat[j], 22, 'blue', 700))
    items.append(T(60, 48, '81 pixel frames = 1 + 4 × 20', 22, 'gold', 700, 'start'))
    items.append(T(60, 256, '21 latent frames: latent k sees its own group and earlier frames only', 22, 'blue', 700, 'start'))
    items.append(T(60, 290, 'Frame 0 is encoded alone, so an image is a one-frame video.', 20, 'muted', 400, 'start'))
    save('frames_1p4k', 900, 310, items)


# ------------------------------------------------------------------ 2 · three ways text enters the model
def text_paths():
    items = []
    cols = [(20, 'Wan 2.1', 'blue'), (485, 'CogVideoX', 'gold'), (950, 'HunyuanVideo', 'red')]
    for x, name, color in cols:
        items.append(T(x + 215, 40, name, 32, color, 700))
    # Wan: video self-attention, text through cross-attention only
    x = 20
    items += [tokens(x + 40, 68, ['video'] * 9), T(x + 330, 89, 'video', 22, 'muted', 400, 'start'),
              box(x + 20, 112, 330, 60, 'Self-attention', None, 'blue', 26),
              box(x + 20, 202, 330, 60, 'Cross-attention', None, 'blue', 26),
              box(x + 20, 292, 330, 60, 'FFN', None, 'blue', 26),
              A(x + 185, 172, x + 185, 198), A(x + 185, 262, x + 185, 288),
              tokens(x + 375, 186, ['text'], 26), tokens(x + 375, 217, ['text'], 26), tokens(x + 375, 248, ['text'], 26),
              T(x + 388, 300, 'umT5', 22, 'muted'), A(x + 372, 232, x + 355, 232, 'green')]
    # CogVideoX: one sequence, shared weights, expert AdaLN
    x = 485
    items += [tokens(x + 32, 68, ['text'] * 3 + ['video'] * 9), T(x + 55, 120, 'text', 22, 'muted'), T(x + 250, 120, 'video', 22, 'muted'),
              box(x + 20, 136, 390, 60, '3D full attention', None, 'gold', 26),
              box(x + 20, 226, 185, 60, 'Text AdaLN', None, 'green', 24),
              box(x + 225, 226, 185, 60, 'Vision AdaLN', None, 'gold', 24),
              box(x + 20, 302, 390, 50, 'Shared FFN', None, 'gold', 24),
              A(x + 112, 196, x + 112, 222), A(x + 318, 196, x + 318, 222)]
    # HunyuanVideo: dual-stream blocks, then single-stream blocks
    x = 950
    items += [tokens(x + 30, 68, ['text'] * 4), tokens(x + 235, 68, ['video'] * 6),
              box(x + 20, 112, 175, 52, 'Text weights', None, 'green', 23),
              box(x + 225, 112, 185, 52, 'Video weights', None, 'gold', 23),
              box(x + 20, 182, 390, 50, 'Joint attention', None, 'red', 24),
              T(x + 400, 254, '× 20 dual-stream', 22, 'muted', 400, 'end'),
              box(x + 20, 266, 390, 86, 'One shared stream', '× 40 single-stream', 'red', 25, 22),
              A(x + 107, 164, x + 107, 180), A(x + 317, 164, x + 317, 180), A(x + 215, 232, x + 215, 264)]
    foot = [('N video tokens', 'text: keys and values only'), ('L + N tokens', 'text updated, weights shared'),
            ('L + N tokens', 'own weights first, then shared')]
    for (x, _, color), (a, b) in zip(cols, foot):
        items += [f'<line x1="{x + 20}" y1="378" x2="{x + 410}" y2="378" stroke="#d4dfe5" stroke-width="2"/>',
                  T(x + 215, 412, a, 25, 'ink', 700), T(x + 215, 446, b, 23, 'muted')]
    save('text_paths', 1400, 462, items)


# ------------------------------------------------------------------ 3 · one training recipe
def train_recipe():
    items = [box(20, 20, 300, 78, 'Causal 3D VAE', 'frozen', 'grey', 27, 22),
             box(20, 120, 300, 78, 'Text encoder', 'frozen', 'grey', 27, 22),
             lock(282, 30), lock(282, 130),
             A(322, 59, 420, 92, 'grey'), A(322, 159, 420, 126, 'grey'),
             box(425, 50, 330, 108, 'Video DiT', 'the only trained part', 'blue', 32, 23),
             A(757, 104, 835, 104, 'blue'),
             R(840, 22, 540, 164, 'green'), T(1110, 60, 'Flow-matching loss', 28, 'green', 700),
             TR(1110, 101, 'x<tspan baseline-shift="sub" font-size="18">t</tspan> = (1 − t)·x<tspan baseline-shift="sub" font-size="18">0</tspan> + t·ε,   t ~ logit-normal', 25),
             TR(1110, 145, '‖ v<tspan baseline-shift="sub" font-size="18">θ</tspan>(x<tspan baseline-shift="sub" font-size="18">t</tspan>, t, c) − (ε − x<tspan baseline-shift="sub" font-size="18">0</tspan>) ‖²', 27),
             T(20, 242, 'Wan 2.1 curriculum: same model, growing data', 25, 'ink', 700, 'start')]
    stages = [('Images', '256 px'), ('Images + video', '192 px, 5 s'), ('Images + video', '480 px'),
              ('Images + video', '720 px'), ('Fine-tune', 'curated clips')]
    w, x = 262, 20
    for j, (a, b) in enumerate(stages):
        col = ['grey', 'gold', 'gold', 'gold', 'green'][j]
        tip = 0 if j == len(stages) - 1 else 22
        pts = f'{x},258 {x + w - tip},258 {x + w},301 {x + w - tip},344 {x},344' + ('' if j == 0 else f' {x + 22},301')
        items.append(f'<polygon points="{pts}" fill="{FILL[col]}" stroke="{C[col]}" stroke-width="2.5"/>')
        cx = x + w / 2 + (8 if j else -4)
        items += [T(cx, 293, a, 25, col, 700), T(cx, 325, b, 22, 'ink')]
        x += w + 9
    items += [R(20, 370, 1360, 62, 'grey', '#f6f8f9', 2, True),
              T(700, 410, 'Video LDM, AnimateDiff: start from a trained image model, freeze it, train only temporal layers', 24, 'muted')]
    save('train_recipe', 1400, 446, items)


# ------------------------------------------------------------------ 4 · what one clip costs
def call_budget():
    items = [box(30, 20, 520, 80, 'Text encoder', 'runs once', 'green', 30, 24),
             A(290, 102, 290, 148, 'line'),
             R(30, 150, 520, 300, 'blue', '#f7fbfd', 3, True),
             T(290, 198, '× steps × (2 with CFG)', 30, 'blue', 700),
             box(75, 236, 430, 170, 'Video DiT', ['N tokens per call', 'attention cost grows as N²'], 'blue', 34, 25),
             A(290, 452, 290, 498, 'line'),
             box(30, 500, 520, 80, 'VAE decoder', 'runs once', 'green', 30, 24)]
    levers = [(140, 'Fewer steps', ['solver, time shift,', 'distillation'], 'green', 552, 205),
              (292, 'Fewer tokens', ['3D VAE, patches'], 'gold', 507, 357),
              (444, 'One call per step', ['guidance', 'distillation'], 'red', 552, 432)]
    for y, title, sub, color, tx, ty in levers:
        items += [box(620, y, 340, 136, title, sub, color, 28, 24), A(618, y + 68, tx, ty, color)]
    save('call_budget', 980, 600, items)


# ------------------------------------------------------------------ 5 · bidirectional vs causal timing
def stream_timeline():
    items = [T(20, 64, 'Bidirectional', 30, 'blue', 700, 'start'), T(20, 98, '50 steps, whole clip', 23, 'muted', 400, 'start')]
    for j in range(25):
        items.append(f'<rect x="{330 + j * 44}" y="40" width="40" height="64" rx="3" fill="{FILL["blue"]}" stroke="{C["blue"]}" stroke-width="1.5"/>')
    items += [f'<line x1="1432" y1="22" x2="1432" y2="122" stroke="{C["red"]}" stroke-width="4"/>',
              T(1424, 140, 'first frame shown', 22, 'red', 700, 'end')]
    items += [T(20, 214, 'Causal', 30, 'gold', 700, 'start'), T(20, 248, '4 steps per chunk', 23, 'muted', 400, 'start')]
    for c in range(6):
        x = 330 + c * 186
        items.append(R(x, 188, 170, 64, 'gold', None, 2, rx=6))
        for s in range(1, 4):
            items.append(f'<line x1="{x + s * 42.5}" y1="194" x2="{x + s * 42.5}" y2="246" stroke="{C["gold"]}" stroke-width="1.5" opacity=".6"/>')
        items.append(T(x + 85, 230, f'chunk {c + 1}', 22, 'ink', 600))
        if c:
            items.append(P(f'M{x + 40} 186 C {x + 20} 160, {x - 120} 160, {x - 140} 186', 'gold', 2.5, True))
    items += [f'<line x1="500" y1="176" x2="500" y2="276" stroke="{C["green"]}" stroke-width="4"/>',
              T(508, 298, 'first frame shown', 22, 'green', 700, 'start'),
              T(1440, 292, 'dashed: KV cache, past chunks are not recomputed', 22, 'gold', 400, 'end'),
              A(330, 312, 1440, 312, 'line', 2.5), T(1440, 340, 'wall-clock time', 22, 'muted', 400, 'end')]
    save('stream_timeline', 1460, 350, items)


if __name__ == '__main__':
    timeline(); pipeline(); vae_blocks(); fewer_calls(); frames_1p4k(); text_paths(); train_recipe(); call_budget(); stream_timeline()
