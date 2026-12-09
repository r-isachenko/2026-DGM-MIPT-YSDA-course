"""Redrawn figures for the ODE / sampler part (one idea per figure, direct labels).

All numbers are measured on the exact Gaussian-mixture denoiser from toy.py.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from toy import *

ROOT = Path(__file__).resolve().parents[1] / 'assets'
BLUE, GREEN, GOLD, RED, GREY, INK, MUTED = '#227aa3', '#36866d', '#ba7c23', '#b4483c', '#9aaab7', '#173047', '#58707d'
plt.rcParams.update({'font.size': 17, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.facecolor': 'white', 'savefig.facecolor': 'white', 'axes.labelcolor': INK,
                     'text.color': INK, 'axes.edgecolor': '#9aaab7', 'xtick.color': '#425b69',
                     'ytick.color': '#425b69', 'legend.frameon': False, 'axes.titleweight': 'bold',
                     'axes.titlesize': 18})
NUM = {}


def save(name):
    plt.savefig(ROOT / name, dpi=160, bbox_inches='tight')
    plt.close()


def err(x, ref):
    return float(np.sqrt(((x - ref) ** 2).sum(1)).mean())


def mode_of(x):
    return np.argmin(((x[:, None] - MU[None]) ** 2).sum(-1), 1)


def spread(x):
    return float(np.sqrt(((x - MU[mode_of(x)]) ** 2).sum(1).mean() / 2))


def modes(ax, color='#c9d6de', r=3 * S):
    for m in MU:
        ax.add_patch(Circle(m, r, fill=False, ec=color, lw=1.6, ls='--'))


def clean(ax, lim=2.75):
    ax.set(aspect='equal', xticks=[], yticks=[], xlim=(-lim, lim), ylim=(-lim, lim))
    for s in ax.spines.values():
        s.set_visible(False)


rng = np.random.default_rng(0)
X0 = initial_noise(3000, rng)
REF = reference(X0)
DATA = sample_data(3000, np.random.default_rng(7))

# ------------------------------------------------------------------ 1. one model, four results
runs = [('Target: data', DATA, INK, 'what we want'),
        ('Euler (= DDIM) · 10 calls', euler(X0, karras(10))[0], BLUE, 'modes too wide'),
        ('Heun · 11 calls', heun(X0, karras(6))[0], GOLD, 'overshoots: star-shaped modes'),
        ('DPM-Solver++ 2M · 10 calls', dpmpp_2m(X0, karras(10))[0], GREEN, 'close to the target')]
fig, axs = plt.subplots(1, 4, figsize=(17, 5.0))
for ax, (title, x, c, verdict) in zip(axs, runs):
    modes(ax)
    ax.scatter(x[:, 0], x[:, 1], s=3, color=c, alpha=.45, rasterized=True)
    clean(ax)
    ax.set_title(title, fontsize=16)
    ax.text(0, -3.05, verdict, ha='center', va='top', fontsize=17, color=c, fontweight='bold')
    ax.text(0, -3.55, f'spread {spread(x):.2f}  (true {S:.2f})', ha='center', va='top', fontsize=14, color=MUTED)
NUM['one_model'] = {t: spread(x) for t, x, _, _ in runs}
fig.tight_layout()
save('ode_one_model.png')

# ------------------------------------------------------------------ 3. what the denoiser says for one noisy point
x = np.array([[0.6, 0.5]])
fig, ax = plt.subplots(figsize=(9.6, 7.0))
modes(ax, '#b9c9d3', 2 * S)
ax.scatter(MU[:, 0], MU[:, 1], s=40, color='#b9c9d3')
ax.scatter(0, 0, marker='+', s=200, color=MUTED)
ax.scatter(*x[0], s=170, color=INK, zorder=4)
ax.text(x[0, 0] - .12, x[0, 1] + .12, 'noisy point x', fontsize=16, ha='right')
for s_show, c, off, txt, ha in [(8.0, RED, (.1, -.2), 'σ = 8: data mean', 'left'),
                                (1.0, GOLD, (-.12, .14), 'σ = 1: between the modes', 'right'),
                                (0.3, GREEN, (.15, .2), 'σ = 0.3: nearest mode', 'left')]:
    d = denoiser(x, s_show)[0]
    ax.annotate('', xy=d, xytext=x[0], arrowprops=dict(arrowstyle='->', color=c, lw=2.2, shrinkA=9, shrinkB=11))
    ax.scatter(*d, s=340, marker='*', color=c, zorder=5, edgecolor='white', linewidth=1)
    ax.text(d[0] + off[0], d[1] + off[1], txt, color=c, fontsize=15, fontweight='bold', va='center', ha=ha)
ax.set(aspect='equal', xticks=[], yticks=[], xlim=(-0.9, 3.2), ylim=(-0.75, 2.45))
for sp in ax.spines.values():
    sp.set_visible(False)
ax.text(-0.85, -0.68, '★ = D(x, σ): the denoiser’s guess of the clean point for the same x', fontsize=14, color=MUTED)
ax.set_title('The same x, different σ: the guess moves from the mean to a mode', fontsize=16)
save('ode_denoiser.png')

# ------------------------------------------------------------------ 4. one Euler / DDIM step
x0 = np.array([[1.25, 1.9]])
s_a, s_b = 1.6, 0.6
fine = karras(400)
fine = fine[(fine < s_a) & (fine > 0)]
_, _, Pf = euler(x0, np.concatenate([[s_a], fine, [0.0]]), traj=True)
den = denoiser(x0, s_a)[0]
x_next = den + (s_b / s_a) * (x0[0] - den)
fig, ax = plt.subplots(figsize=(9.6, 6.6))
ax.plot(Pf[:, 0, 0], Pf[:, 0, 1], color=GREY, lw=2.4, ls=':', label='exact ODE path (many tiny steps)')
ax.plot([x0[0, 0], den[0]], [x0[0, 1], den[1]], color=MUTED, lw=1.5, ls='--')
ax.annotate('', xy=x_next, xytext=x0[0], arrowprops=dict(arrowstyle='->', color=GOLD, lw=3.5, shrinkA=8, shrinkB=8))
ax.scatter(*x0[0], s=150, color=INK, zorder=4)
ax.scatter(*den, s=380, marker='*', color=GREEN, zorder=4, edgecolor='white')
ax.scatter(*x_next, s=150, color=GOLD, zorder=4)
ax.text(x0[0, 0] + .1, x0[0, 1] + .05, 'x  (σ = 1.6)', fontsize=17)
ax.text(den[0] + .1, den[1] - .05, 'D(x, σ)', fontsize=17, color=GREEN, fontweight='bold', va='top')
ax.text(x_next[0] + .12, x_next[1], 'x′  (σ′ = 0.6)', fontsize=17, color=GOLD, fontweight='bold', va='center')
ax.text(.02, .04, 'One Euler step = DDIM step: x′ = D + (σ′/σ)(x − D).\nWe keep 0.6 / 1.6 = 37.5 % of the way from D to x.',
        transform=ax.transAxes, fontsize=15, color=INK)
pts = np.vstack([x0[0], den, Pf[:, 0]])
ax.set(aspect='equal', xticks=[], yticks=[], xlim=(pts[:, 0].min() - .3, pts[:, 0].max() + 1.3),
       ylim=(pts[:, 1].min() - .75, pts[:, 1].max() + .55))
for sp in ax.spines.values():
    sp.set_visible(False)
ax.legend(loc='upper left', fontsize=14)
save('ode_step.png')

# ------------------------------------------------------------------ 5. error vs calls, and where the grid puts the calls
fig, axs = plt.subplots(1, 2, figsize=(17, 5.6), gridspec_kw={'width_ratios': [1.15, 1]})
nfes = [6, 8, 12, 16, 24, 32, 48, 64, 128]
curves = {}
for name, c in [('Euler = DDIM', BLUE), ('Heun', GOLD), ('DPM-Solver++ 2M', GREEN)]:
    r = []
    for n in nfes:
        if name == 'Heun':
            x, k = heun(X0, karras(n // 2 + 1))
        elif name == 'Euler = DDIM':
            x, k = euler(X0, karras(n))
        else:
            x, k = dpmpp_2m(X0, karras(n))
        r.append((k, err(x, REF)))
    r = np.array(r)
    curves[name] = r.tolist()
    axs[0].loglog(r[:, 0], r[:, 1], 'o-', color=c, lw=2.8, ms=6)
    axs[0].text(r[-1, 0] * 1.08, r[-1, 1], name, color=c, fontsize=15, fontweight='bold', va='center')
axs[0].annotate('Heun: worse than Euler\nwith very few calls', xy=(9, 0.66), xytext=(14, 3.0), fontsize=15, color=GOLD,
                arrowprops=dict(arrowstyle='->', color=GOLD))
axs[0].set(xlabel='network calls (NFE)', ylabel='error vs exact ODE solution', xlim=(5, 330), ylim=(3e-4, 12),
           title='More calls → smaller error; order sets the slope')
axs[0].set_xticks([6, 12, 32, 64, 128], ['6', '12', '32', '64', '128'])
axs[0].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
axs[0].grid(alpha=.15, which='both')
NUM['order'] = curves
ax = axs[1]
grids = [('uniform in σ', uniform, GREY), ('uniform in log σ', loglinear, BLUE), ('Karras, ρ = 7', karras, GOLD)]
for row, (name, f, c) in enumerate(grids):
    s = f(12)[:-1]
    y = 2 - row
    ax.hlines(y, 0.004, 20, color='#dfe7eb', lw=10)
    ax.scatter(s, np.full_like(s, y), s=90, color=c, zorder=3, edgecolor='white')
    e = err(euler(X0, f(12))[0], REF)
    ax.text(19, y + .28, f'{name}', fontsize=15, color=c, fontweight='bold')
    ax.text(0.0045, y + .28, f'Euler error at 12 calls: {e:.2f}', fontsize=14, color=INK, ha='right')
    NUM.setdefault('grid12', {})[name] = e
ax.set_xscale('log')
ax.set_xlim(26, 0.003)
ax.set_ylim(-.6, 2.8)
ax.set_yticks([])
ax.spines['left'].set_visible(False)
ax.set_xlabel('noise level σ   (generation runs left → right)')
ax.set_title('Same 12 calls, different places')
ax.axvspan(1.6, 0.3, color='#fff6e8', zorder=0)
ax.text(0.7, -.45, 'modes separate here', ha='center', fontsize=14, color=GOLD)
fig.tight_layout()
save('ode_order_grid.png')

# ------------------------------------------------------------------ 6. what DDIM and 2M assume about D inside a step
x1 = X0[7:8].copy()
fine = karras(2000)
_, _, Pf = euler(x1, fine, traj=True)
lam_f = -np.log(fine[:-1])
D_f = np.array([denoiser(Pf[i], fine[i])[0, 0] for i in range(len(fine) - 1)])
coarse = karras(7)[:-1]
lam_c = -np.log(coarse)
D_c = np.interp(lam_c, lam_f, D_f)
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.plot(lam_f, D_f, color=INK, lw=3, label='true D along the path')
for i in range(len(coarse) - 1):
    ax.plot([lam_c[i], lam_c[i + 1]], [D_c[i], D_c[i]], color=BLUE, lw=3.2, label='DDIM: D frozen within a step' if i == 0 else None)
    if i > 0:
        sl = (D_c[i] - D_c[i - 1]) / (lam_c[i] - lam_c[i - 1])
        ax.plot([lam_c[i], lam_c[i + 1]], [D_c[i], D_c[i] + sl * (lam_c[i + 1] - lam_c[i])], color=GOLD, lw=3.2, ls='--',
                label='2M: D continued as a line' if i == 1 else None)
ax.scatter(lam_c, D_c, color=INK, s=70, zorder=3, label='network calls')
ax.set(xlabel='log-noise time  λ = −log σ   (generation runs left → right)', ylabel='D(x, σ), first coordinate')
ax.legend(loc='upper right', fontsize=15)
ax.set_ylim(min(D_f.min(), D_c.min()) - .35, max(D_f.max(), D_c.max()) + .25)
ax.grid(alpha=.15)
ax.set_title('The solver only needs to guess how D changes between calls')
save('ode_multistep.png')

# ------------------------------------------------------------------ 7. noise vs determinism, and guidance
fig, axs = plt.subplots(1, 3, figsize=(17.5, 5.4), gridspec_kw={'width_ratios': [1, 1, 1.35]})
seeds = initial_noise(4, np.random.default_rng(31))
cols = [BLUE, GOLD, GREEN, RED]
steps = [10, 20, 40, 80, 160]
for ax, kind, title in [(axs[0], 'ode', 'ODE: same seed, more steps'), (axs[1], 'sde', 'Ancestral: same seed, more steps')]:
    modes(ax, '#c9d6de', 2.2 * S)
    for k, n in enumerate(steps):
        if kind == 'ode':
            x = euler(seeds, karras(n))[0]
        else:
            x = ancestral(seeds, karras(n), np.random.default_rng(100 + n))[0]
        for j in range(len(seeds)):
            ax.scatter(*x[j], s=40 + 40 * k, color=cols[j], alpha=.85, edgecolor='white', zorder=3)
    clean(ax)
    ax.set_title(title, fontsize=16)
axs[0].text(0, -3.05, 'one colour = one seed: it stays put', ha='center', va='top', fontsize=15, color=INK)
axs[1].text(0, -3.05, 'the same seed lands on different modes', ha='center', va='top', fontsize=15, color=INK)
D7 = lambda x, s: guided_denoiser(x, s, 7)
X0g = X0[:1500]
ref7 = heun(X0g, karras(3000), D7)[0]
cfg = {}
for name, c in [('Euler = DDIM', BLUE), ('Heun', GOLD), ('DPM-Solver++ 2M', GREEN)]:
    r = []
    for n in [8, 10, 12, 16, 24, 32, 48]:
        if name == 'Heun':
            x, k = heun(X0g, karras(n // 2 + 1), D7)
        elif name == 'Euler = DDIM':
            x, k = euler(X0g, karras(n), D7)
        else:
            x, k = dpmpp_2m(X0g, karras(n), D7)
        r.append((k, err(x, ref7)))
    r = np.array(r)
    cfg[name] = r.tolist()
    axs[2].loglog(r[:, 0], r[:, 1], 'o-', color=c, lw=2.8)
    axs[2].text(r[-1, 0] * 1.07, r[-1, 1], name, color=c, fontsize=14, fontweight='bold', va='center')
axs[2].set(xlabel='network calls (NFE)', ylabel='error vs exact guided ODE', xlim=(7, 120),
           title='Strong guidance (w = 7)')
axs[2].set_xticks([8, 16, 32, 48], ['8', '16', '32', '48'])
axs[2].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
axs[2].text(8.2, 0.004, 'few calls: plain Euler is safest', fontsize=14, color=INK)
axs[2].grid(alpha=.15, which='both')
NUM['cfg7'] = cfg
fig.text(.33, -.03, 'Marker size grows with the number of steps (10 → 160).', ha='center', fontsize=13, color=MUTED)
fig.tight_layout()
save('ode_noise_cfg.png')

(Path(__file__).resolve().parent / 'numbers_ode.json').write_text(json.dumps(NUM, indent=1))
print(json.dumps({'one_model': NUM['one_model'], 'grid12': NUM['grid12']}, indent=1))
print('order', {k: [(int(a), round(b, 3)) for a, b in v] for k, v in NUM['order'].items()})
print('cfg7', {k: [(int(a), round(b, 3)) for a, b in v] for k, v in NUM['cfg7'].items()})
