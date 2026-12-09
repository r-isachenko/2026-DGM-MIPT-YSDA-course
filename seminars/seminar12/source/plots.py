"""Video-part plots for Seminar 12 (token counts, attention masks, resolution shift).

Every curve below is computed with the exact Gaussian-mixture denoiser in toy.py or with
closed-form arithmetic (token counts, SNR). None of them is a measured image or video model.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from toy import *

ROOT = Path(__file__).resolve().parents[1] / 'assets'
BLUE, GREEN, GOLD, RED, GREY, INK = '#227aa3', '#36866d', '#ba7c23', '#b4483c', '#8ba3af', '#173047'
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.facecolor': 'white', 'savefig.facecolor': 'white', 'axes.labelcolor': INK,
                     'text.color': INK, 'axes.edgecolor': '#9aaab7', 'xtick.color': '#425b69',
                     'ytick.color': '#425b69', 'legend.frameon': False})
NUMBERS = {}


def save(name):
    plt.savefig(ROOT / name, dpi=160, bbox_inches='tight')
    plt.close()


def err(x, ref):
    return float(np.sqrt(((x - ref) ** 2).sum(1)).mean())


def mode_of(x):
    return np.argmin(((x[:, None] - MU[None]) ** 2).sum(-1), 1)


def spread(x):
    return float(np.sqrt(((x - MU[mode_of(x)]) ** 2).sum(1).mean() / 2))


# ---------------------------------------------------------------- 11. video token counts (arithmetic)
models = [
    ('SD 1.5 · 512²', 64 * 64, 'U-Net latent positions 64 × 64'),
    ('FLUX.1 · 1024²', 64 * 64, '128² latent, 2 × 2 patches'),
    ('LTX-Video (paper) · 768×512 · 121 f', 16 * 16 * 24, '32 × 32 × 8 VAE, no patching'),
    ('CogVideoX 1.0 · 720×480 · 49 f', 13 * 30 * 45, '4 × 8 × 8 VAE, 2 × 2 patches'),
    ('Wan 2.1 · 832×480 · 81 f', 21 * 30 * 52, '4 × 8 × 8 VAE, 1 × 2 × 2 patches'),
    ('Wan 2.1 · 1280×720 · 81 f', 21 * 45 * 80, '4 × 8 × 8 VAE, 1 × 2 × 2 patches'),
    ('HunyuanVideo · 1280×720 · 129 f', 33 * 45 * 80, '4 × 8 × 8 VAE, 1 × 2 × 2 patches'),
]
NUMBERS['tokens'] = {m: n for m, n, _ in models}
fig, ax = plt.subplots(figsize=(11.5, 5.2))
names = [m for m, _, _ in models][::-1]
vals = np.array([n for _, n, _ in models][::-1])
cols = [GOLD if 'f' in m.split('·')[-1] and m.split('·')[-1].strip().endswith('f') else BLUE for m in names]
ax.barh(names, vals, color=cols)
for y, v in enumerate(vals):
    ax.text(v * 1.08, y, f'{v:,} tokens · {(v / 4096) ** 2:,.0f}× FLUX attention'.replace(',', ' '), va='center', fontsize=13)
ax.set_xscale('log')
ax.set_xlim(2e3, 2e7)
ax.set_xlabel('tokens per denoiser call (log scale)')
ax.tick_params(axis='y', labelsize=14)
save('tokens.png')

# ---------------------------------------------------------------- 12. factorised versus full attention masks
T, P = 4, 6
n = T * P
frame = np.repeat(np.arange(T), P)
pos = np.tile(np.arange(P), T)
spatial = (frame[:, None] == frame[None]).astype(float)
temporal = (pos[:, None] == pos[None]).astype(float)
full = np.ones((n, n))
causal = (frame[:, None] >= frame[None]).astype(float)
fig, axs = plt.subplots(2, 2, figsize=(8.4, 8.6))
for ax, m, title in zip(axs.flat, [spatial, temporal, full, causal],
                        ['Spatial: same frame', 'Temporal: same position', 'Full 3D', 'Frame-causal 3D']):
    ax.imshow(m, cmap='Blues', vmin=-.15, vmax=1.15)
    for k in range(1, T):
        ax.axhline(k * P - .5, color='white', lw=2)
        ax.axvline(k * P - .5, color='white', lw=2)
    ax.set_title(f'{title}\n{int(m.sum())} of {n * n} pairs', fontsize=17, linespacing=1.35)
    ax.set_xticks([P * k + P / 2 - .5 for k in range(T)], [f'f{k}' for k in range(T)])
    ax.set_yticks([P * k + P / 2 - .5 for k in range(T)], [f'f{k}' for k in range(T)])
    ax.tick_params(labelsize=15)
fig.tight_layout(h_pad=1.6)
save('attention_masks.png')

# ---------------------------------------------------------------- 13. resolution-dependent shift
t = np.linspace(0.01, 0.99, 300)
fig, axs = plt.subplots(1, 2, figsize=(14.5, 4.9))
plt.rcParams['font.size'] = 17
for k, c, name in [(1, BLUE, '256² (reference)'), (2, GREEN, '512²'), (4, GOLD, '1024²')]:
    snr = (1 - t) ** 2 * k ** 2 / t ** 2
    axs[0].semilogy(t, snr, color=c, lw=2.4, label=name)
    ts = shift(t, k)
    axs[1].semilogy(t, (1 - ts) ** 2 * k ** 2 / ts ** 2, color=c, lw=2.4, ls='-' if k == 1 else '--', label=f'{name}, α = {k}')
for ax, title in zip(axs, ['Same t: larger images are less noisy at the coarse scale', 'After shift t ↦ αt / (1 + (α−1)t): curves coincide']):
    ax.set(xlabel='rectified-flow time t', ylabel='SNR at the 256² scale', title=title)
    ax.title.set_fontsize(16.5)
    ax.legend(loc='upper right', fontsize=16)
    ax.grid(alpha=.15, which='both')
fig.tight_layout()
save('shift_snr.png')

fig, ax = plt.subplots(figsize=(7.6, 5.2))
u = np.linspace(1, 0, 31)
for a, c in [(1, BLUE), (3, GREEN), (5, GOLD)]:
    ax.plot(np.arange(31), shift(u, a), 'o-', ms=4, color=c, lw=2.2, label=f'shift α = {a}')
ax.set(xlabel='sampling step (30 steps)', ylabel='time t (1 = noise)', title='Shifted grids spend longer near noise')
ax.title.set_fontsize(17)
ax.legend(fontsize=16)
ax.grid(alpha=.15)
NUMBERS['steps_above_0.9_of_50'] = {a: int((shift(np.linspace(1, 0, 51)[:-1], a) > 0.9).sum()) for a in (1, 3, 5)}
fig.tight_layout()
save('shift_schedule.png')

(Path(__file__).resolve().parent / 'numbers.json').write_text(json.dumps(NUMBERS, indent=1, default=float))
print('video plots written:', sorted(NUMBERS))
