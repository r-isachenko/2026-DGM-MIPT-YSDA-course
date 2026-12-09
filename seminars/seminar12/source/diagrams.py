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
    X = lambda d: 262 + (d - 2022) * 190 if d <= 2024 else 642 + (d - 2024) * 414
    ax = 100
    fam = {'grey': 'U-Net + temporal layers', 'blue': 'Full 3D transformer', 'red': 'Streaming, causal'}
    events = [(2022.27, 'VDM', 'grey', 'u1', 0), (2023.27, 'Video LDM', 'grey', 'd1', 0), (2023.53, 'AnimateDiff', 'grey', 'u1', 0),
              (2023.88, 'SVD', 'grey', 'd1', 0), (2024.12, 'Sora report', 'blue', 'u1', 0), (2024.53, 'Diffusion Forcing', 'red', 'u2', -40),
              (2024.6, 'CogVideoX', 'blue', 'u1', 8), (2024.92, 'HunyuanVideo', 'blue', 'u2', 30), (2024.95, 'CausVid', 'red', 'd1', -50),
              (2025.0, 'LTX-Video', 'blue', 'd2', 40), (2025.15, 'Wan 2.1', 'blue', 'u1', 4), (2025.45, 'Self Forcing', 'red', 'd1', 0),
              (2025.55, 'Wan 2.2', 'blue', 'u1', 8)]
    items = []
    for j, (c, name) in enumerate(fam.items()):
        y = 52 + j * 46
        items += [f'<circle cx="16" cy="{y - 8}" r="9" fill="{C[c]}"/>', T(34, y, name, 22, c, 700, 'start')]
    for year in range(2022, 2026):
        x = X(year)
        items += [f'<line x1="{x}" y1="26" x2="{x}" y2="178" stroke="#e2e9ed" stroke-width="2"/>', T(x + 5, 20, str(year), 18, 'muted', 400, 'start')]
    items.append(f'<line x1="250" y1="{ax}" x2="1390" y2="{ax}" stroke="#9fb1bb" stroke-width="3"/>')
    rows = {'u1': ax - 20, 'u2': ax - 50, 'd1': ax + 40, 'd2': ax + 70}
    for d, label, c, row, dx in events:
        x = X(d)
        y = rows[row]
        if row in ('u2', 'd2'):
            y_end = y + 6 if row == 'u2' else y - 20
            items.append(f'<line x1="{x}" y1="{ax}" x2="{x + dx}" y2="{y_end}" stroke="{C[c]}" stroke-width="1.5" opacity=".6"/>')
        items.append(f'<circle cx="{x}" cy="{ax}" r="8" fill="{C[c]}" stroke="white" stroke-width="2"/>')
        items.append(T(x + dx, y, label, 22, c, 700))
    save('timeline', 1400, 182, items)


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
    timeline(); text_paths(); train_recipe(); call_budget(); stream_timeline()
