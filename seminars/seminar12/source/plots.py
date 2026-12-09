"""Measured toy plots for Seminar 12.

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


rng = np.random.default_rng(0)
X0 = initial_noise(3000, rng)
REF = reference(X0)
DATA = sample_data(3000, np.random.default_rng(7))

# ---------------------------------------------------------------- 1. one model, many samplers
runs = [('Data', DATA, None),
        ('Ancestral · 1000', ancestral(X0, karras(1000), np.random.default_rng(1))[0], 1000),
        ('Euler = DDIM (same grid) · 10', euler(X0, karras(10))[0], 10),
        ('Heun · 11', heun(X0, karras(6))[0], 11),
        ('DPM-Solver++ 2M · 10', dpmpp_2m(X0, karras(10))[0], 10)]
fig, axs = plt.subplots(1, 5, figsize=(17, 3.9))
for ax, (name, x, nfe) in zip(axs, runs):
    ax.scatter(x[:, 0], x[:, 1], s=2, alpha=.35, color=INK if nfe is None else BLUE, rasterized=True)
    ax.set_title(name if nfe is None else name.replace('·', '·') + ' NFE', fontsize=15)
    ax.set(xlim=(-2.9, 2.9), ylim=(-2.9, 2.9), aspect='equal', xticks=[], yticks=[])
    if nfe is not None:
        ax.text(0, -2.65, f'within-mode std {spread(x):.3f}', ha='center', fontsize=12.5, color='#425b69')
    else:
        ax.text(0, -2.65, f'true std {S:.3f}', ha='center', fontsize=12.5, color='#425b69')
fig.tight_layout()
save('samplers_grid.png')
NUMBERS['grid_spread'] = {name: spread(x) for name, x, _ in runs}

# ---------------------------------------------------------------- 2. SDE versus ODE paths
sig = karras(400)
x_start = initial_noise(24, np.random.default_rng(11))
_, _, p_sde = ancestral(x_start, sig, np.random.default_rng(12), traj=True)
_, _, p_ode = euler(x_start, sig, traj=True)
grid_s = np.exp(np.linspace(np.log(20), np.log(0.01), 220))
grid_x = np.linspace(-4.5, 4.5, 300)
dens = np.zeros((len(grid_x), len(grid_s)))
for j, s in enumerate(grid_s):
    var = S ** 2 + s ** 2
    for m, p in zip(MU[:, 0], PI):
        dens[:, j] += p * np.exp(-(grid_x - m) ** 2 / (2 * var)) / np.sqrt(var)
fig, axs = plt.subplots(1, 2, figsize=(14, 4.6), sharey=True)
for ax, p, title, c in [(axs[0], p_sde, 'Reverse SDE (ancestral, 400 steps)', GOLD),
                        (axs[1], p_ode, 'Probability-flow ODE (400 steps)', BLUE)]:
    ax.pcolormesh(np.log10(grid_s), grid_x, dens / dens.max(0, keepdims=True), cmap='Blues', shading='auto', alpha=.55)
    s_axis = np.log10(np.maximum(sig, 1e-2))
    for k in range(p.shape[1]):
        ax.plot(s_axis, p[:, k, 0], color=c, lw=1.2, alpha=.85)
    ax.set_xlim(np.log10(20), np.log10(0.01))
    ax.set_ylim(-4.5, 4.5)
    ax.set_xticks([1, 0, -1, -2], ['10', '1', '0.1', '0.01'])
    ax.set_xlabel('noise level σ  (sampling runs left → right)')
    ax.set_title(title, fontsize=16)
axs[0].set_ylabel('first coordinate x₁')
fig.text(.5, -.04, 'Background: exact marginal density p_σ(x₁), normalised per σ. Same 24 initial noises in both panels.', ha='center', fontsize=13, color='#425b69')
fig.tight_layout()
save('sde_vs_ode.png')

# ---------------------------------------------------------------- 3. the denoiser points the way
s0 = 0.8
g = np.linspace(-3.2, 3.2, 17)
gx, gy = np.meshgrid(g, g)
pts = np.stack([gx.ravel(), gy.ravel()], 1)
d = denoiser(pts, s0) - pts
fine = np.linspace(-3.4, 3.4, 260)
fx, fy = np.meshgrid(fine, fine)
fp = np.stack([fx.ravel(), fy.ravel()], 1)
var = S ** 2 + s0 ** 2
logp = np.log(sum(p * np.exp(-((fp - m) ** 2).sum(1) / (2 * var)) for m, p in zip(MU, PI)))
fig, ax = plt.subplots(figsize=(6.6, 6.2))
ax.contourf(fx, fy, logp.reshape(fx.shape), levels=14, cmap='Blues', alpha=.75)
ax.quiver(pts[:, 0], pts[:, 1], d[:, 0], d[:, 1], angles='xy', scale_units='xy', scale=1.6, color=INK, width=.004, alpha=.8)
ax.scatter(MU[:, 0], MU[:, 1], color=GOLD, s=60, zorder=3, label='data modes')
ax.set(aspect='equal', xticks=[], yticks=[], title=f'D(x, σ) − x at σ = {s0}')
ax.legend(loc='lower center', bbox_to_anchor=(.5, -.12), ncol=1)
save('denoiser_field.png')

# ---------------------------------------------------------------- 4. one DDIM / Euler step geometry
x_s = np.array([[1.6, 2.7]])
s_a, s_b = 1.5, 0.6
den = denoiser(x_s, s_a)[0]
x_next = den + (s_b / s_a) * (x_s[0] - den)
fig, ax = plt.subplots(figsize=(7.4, 5.6))
ax.contourf(fx, fy, np.log(sum(p * np.exp(-((fp - m) ** 2).sum(1) / (2 * (S ** 2 + s_a ** 2))) for m, p in zip(MU, PI))).reshape(fx.shape), levels=12, cmap='Blues', alpha=.45)
ax.plot([x_s[0, 0], den[0]], [x_s[0, 1], den[1]], color=GREY, lw=2, ls='--')
ax.scatter(*x_s[0], s=120, color=INK, zorder=4)
ax.scatter(*den, s=120, color=GREEN, zorder=4)
ax.scatter(*x_next, s=120, color=GOLD, zorder=4)
ax.annotate('current state x  (σ = 1.5)', x_s[0], xytext=(8, 10), textcoords='offset points', fontsize=15)
ax.annotate('denoised estimate D(x, σ)', den, xytext=(-30, -26), textcoords='offset points', fontsize=15, color=GREEN)
ax.annotate("next state  x′ = D + (σ′/σ)(x − D)", x_next, xytext=(12, -6), textcoords='offset points', fontsize=15, color=GOLD)
ax.scatter(MU[:, 0], MU[:, 1], color=GOLD, s=25, alpha=.6)
ax.set(aspect='equal', xticks=[], yticks=[], xlim=(-1.2, 3.6), ylim=(-0.8, 3.3))
ax.set_title('One step keeps the fraction σ′/σ of the residual x − D', fontsize=15)
save('ddim_step.png')

# ---------------------------------------------------------------- 5. flow-matching paths
xs = np.random.default_rng(21).standard_normal((60, 2))
ts = np.linspace(1, 0, 401)
path = [xs]
x = xs.copy()
for t, tn in zip(ts[:-1], ts[1:]):
    if tn == 0:
        x = denoiser(x / (1 - t), t / (1 - t))
    else:
        x = x + (tn - t) * fm_velocity(x, t)
    path.append(x)
path = np.array(path)
fig, ax = plt.subplots(figsize=(7.2, 6.2))
for k in range(path.shape[1]):
    ax.plot(path[:, k, 0], path[:, k, 1], color=BLUE, lw=1, alpha=.6)
ax.scatter(xs[:, 0], xs[:, 1], s=14, color=GREY, label='t = 1: noise', zorder=3)
ax.scatter(path[-1, :, 0], path[-1, :, 1], s=18, color=GOLD, label='t = 0: data', zorder=3)
ax.set(aspect='equal', xticks=[], yticks=[], title='Exact rectified-flow ODE paths')
ax.legend(loc='lower center', bbox_to_anchor=(.5, -.14), ncol=2)
save('fm_paths.png')

# ---------------------------------------------------------------- 6. convergence order
nfes = np.array([6, 8, 12, 16, 24, 32, 48, 64, 96, 128])
res = {'Euler (= DDIM)': [], 'Heun': [], 'DPM-Solver++ 2M': []}
for n in nfes:
    res['Euler (= DDIM)'].append((n, err(euler(X0, karras(n))[0], REF)))
    xh, nh = heun(X0, karras(n // 2 + 1))
    res['Heun'].append((nh, err(xh, REF)))
    res['DPM-Solver++ 2M'].append((n, err(dpmpp_2m(X0, karras(n))[0], REF)))
NUMBERS['order'] = res
fig, ax = plt.subplots(figsize=(8.6, 5.4))
for (name, r), c in zip(res.items(), [BLUE, GOLD, GREEN]):
    r = np.array(r)
    ax.loglog(r[:, 0], r[:, 1], 'o-', lw=2.4, color=c, label=name)
ax.loglog([16, 128], [0.06, 0.06 / 8], color=GREY, ls='--', lw=1.4)
ax.text(45, 0.026, 'slope −1', color='#58707d', fontsize=14)
ax.loglog([16, 128], [0.02, 0.02 / 64], color=GREY, ls=':', lw=1.6)
ax.text(70, 0.0012, 'slope −2', color='#58707d', fontsize=14)
ax.set(xlabel='denoiser calls (NFE)', ylabel='distance to converged ODE', ylim=(5e-4, 12))
ax.set_xticks([6, 8, 12, 16, 32, 64, 128], ['6', '8', '12', '16', '32', '64', '128'])
ax.legend(loc='upper right')
ax.grid(alpha=.15, which='both')
save('order.png')

# ---------------------------------------------------------------- 7. schedules
fig, axs = plt.subplots(1, 2, figsize=(14.5, 4.9))
n = 12
for f, c, name in [(uniform, GREY, 'uniform in σ'), (loglinear, BLUE, 'uniform in log σ'), (karras, GOLD, 'Karras, ρ = 7')]:
    s = f(n)[:-1]
    axs[0].semilogy(np.arange(1, n + 1), s, 'o-', color=c, lw=2.2, label=name)
    r = [(m, err(euler(X0, f(m))[0], REF)) for m in [6, 8, 12, 16, 24, 32, 48, 64]]
    r = np.array(r)
    axs[1].loglog(r[:, 0], r[:, 1], 'o-', color=c, lw=2.2, label=name)
    NUMBERS.setdefault('schedules', {})[name] = r.tolist()
axs[0].set(xlabel='step index (12 steps)', ylabel='σ before the step', title='Where the 12 evaluations go')
axs[0].legend(loc='upper right')
axs[1].set(xlabel='NFE', ylabel='error vs converged ODE', title='Euler with each grid')
axs[1].set_xticks([6, 8, 12, 16, 32, 64], ['6', '8', '12', '16', '32', '64'])
for ax in axs:
    ax.grid(alpha=.15, which='both')
fig.tight_layout()
save('schedules.png')

# curvature along the exact trajectory: where do directions change?
sig = karras(800)
_, _, P = euler(X0[:400], sig, traj=True)
dirs = []
for i in range(len(sig) - 2):
    a = (P[i] - denoiser(P[i], sig[i])) / sig[i]
    b = (P[i + 1] - denoiser(P[i + 1], sig[i + 1])) / sig[i + 1]
    cos = (a * b).sum(1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1) + 1e-12)
    dirs.append(np.degrees(np.arccos(np.clip(cos, -1, 1))).mean() / abs(np.log(sig[i + 1] / sig[i])))
fig, ax = plt.subplots(figsize=(8.6, 4.6))
ax.semilogx(sig[1:-1], dirs, color=BLUE, lw=2.4)
ax.set_xlim(20, 0.004)
ax.set(xlabel='σ (sampling runs left → right)', ylabel='turn of dx/dσ, degrees per unit log σ', title='The direction turns where the modes separate (σ ≈ 1)')
ax.grid(alpha=.15, which='both')
save('curvature.png')

# ---------------------------------------------------------------- 8. what a multistep solver assumes about D
x1 = X0[7:8].copy()
fine = karras(2000)
_, _, Pf = euler(x1, fine, traj=True)
lam_f = -np.log(fine[:-1])
D_f = np.array([denoiser(Pf[i], fine[i])[0, 0] for i in range(len(fine) - 1)])
coarse = karras(10)[:-1]
lam_c = -np.log(coarse)
D_c = np.interp(lam_c, lam_f, D_f)
fig, ax = plt.subplots(figsize=(8.8, 5.0))
ax.plot(lam_f, D_f, color=INK, lw=2.4, label='exact D along the trajectory')
for i in range(len(coarse) - 1):
    ax.plot([lam_c[i], lam_c[i + 1]], [D_c[i], D_c[i]], color=BLUE, lw=2.4, label='1st order (DDIM): D constant' if i == 0 else None)
    if i > 0:
        slope = (D_c[i] - D_c[i - 1]) / (lam_c[i] - lam_c[i - 1])
        ax.plot([lam_c[i], lam_c[i + 1]], [D_c[i], D_c[i] + slope * (lam_c[i + 1] - lam_c[i])], color=GOLD, lw=2.4, ls='--', label='2M: D linear in λ' if i == 1 else None)
ax.scatter(lam_c, D_c, color=INK, zorder=3, s=40)
ax.set(xlabel='λ = −log σ  (sampling runs left → right)', ylabel='first coordinate of D(x, σ)', title='Inside each step the solver must guess how D changes')
ax.legend(loc='upper right', fontsize=13)
ax.grid(alpha=.15)
save('multistep.png')

# ---------------------------------------------------------------- 9. stochastic versus deterministic
N = 20000
X0b = initial_noise(N, np.random.default_rng(3))
steps = [6, 10, 16, 32, 64, 128, 256]
sp = {'Euler (ODE)': [], 'DPM-Solver++ 2M (ODE)': [], 'Euler ancestral (SDE)': []}
for n in steps:
    sp['Euler (ODE)'].append(spread(euler(X0b, karras(n))[0]))
    sp['DPM-Solver++ 2M (ODE)'].append(spread(dpmpp_2m(X0b, karras(n))[0]))
    sp['Euler ancestral (SDE)'].append(spread(ancestral(X0b, karras(n), np.random.default_rng(4))[0]))
X0c = X0[:600]
REFc = REF[:600]
same = {'Euler (ODE)': [], 'Euler ancestral (SDE)': []}
for n in steps:
    same['Euler (ODE)'].append(err(euler(X0c, karras(n))[0], REFc))
    same['Euler ancestral (SDE)'].append(err(ancestral(X0c, karras(n), np.random.default_rng(5))[0], REFc))
NUMBERS['stochastic_spread'] = sp
NUMBERS['same_noise'] = same
fig, axs = plt.subplots(1, 2, figsize=(14.5, 4.9))
for (name, v), c in zip(sp.items(), [BLUE, GREEN, GOLD]):
    axs[0].semilogx(steps, v, 'o-', color=c, lw=2.2, label=name)
axs[0].axhline(S, color=INK, ls='--', lw=1.3)
axs[0].text(140, S + .002, 'true std', fontsize=13)
axs[0].set(xlabel='steps', ylabel='within-mode std of samples', title='Distribution: both families converge')
axs[0].set_xticks(steps, [str(s) for s in steps])
axs[0].legend(loc='upper right', fontsize=13)
for (name, v), c in zip(same.items(), [BLUE, GOLD]):
    axs[1].loglog(steps, v, 'o-', color=c, lw=2.2, label=name)
axs[1].set(xlabel='steps', ylabel='distance to converged ODE sample', title='Same initial noise: only the ODE converges')
axs[1].set_xticks(steps, [str(s) for s in steps])
axs[1].legend(loc='center right', fontsize=13)
for ax in axs:
    ax.grid(alpha=.15, which='both')
fig.tight_layout()
save('stochastic.png')

# ---------------------------------------------------------------- 10. guidance makes the field stiffer
fig, axs = plt.subplots(1, 3, figsize=(16, 4.9), gridspec_kw={'width_ratios': [1, 1, 1.6]})
X0g = X0[:1500]
for ax, w, c in [(axs[0], 1, BLUE), (axs[1], 7, GOLD)]:
    D = lambda x, s, w=w: guided_denoiser(x, s, w)
    xg = heun(X0g, karras(200), D)[0]
    ax.scatter(xg[:, 0], xg[:, 1], s=3, color=c, alpha=.5, rasterized=True)
    ax.scatter(MU[LABEL == 1, 0], MU[LABEL == 1, 1], marker='x', s=70, color=INK)
    ax.set(aspect='equal', xticks=[], yticks=[], xlim=(-2.9, 2.9), ylim=(-2.9, 2.9), title=f'Guided samples, w = {w}')
    ax.text(0, -2.6, f'within-mode std {spread(xg):.3f}', ha='center', fontsize=13, color='#425b69')
axs = [None, axs[2]]
D7 = lambda x, s: guided_denoiser(x, s, 7)
ref7 = heun(X0g, karras(3000), D7)[0]
cfg = {'Euler (= DDIM)': [], 'Heun': [], 'DPM-Solver++ 2M': []}
for n in [8, 10, 12, 16, 24, 32, 48]:
    cfg['Euler (= DDIM)'].append((n, err(euler(X0g, karras(n), D7)[0], ref7)))
    xh, nh = heun(X0g, karras(n // 2 + 1), D7)
    cfg['Heun'].append((nh, err(xh, ref7)))
    cfg['DPM-Solver++ 2M'].append((n, err(dpmpp_2m(X0g, karras(n), D7)[0], ref7)))
NUMBERS['cfg7'] = cfg
for (name, r), c in zip(cfg.items(), [BLUE, GOLD, GREEN]):
    r = np.array(r)
    axs[1].loglog(r[:, 0], r[:, 1], 'o-', color=c, lw=2.2, label=name)
axs[1].set(xlabel='NFE', ylabel='error vs converged guided ODE', title='Guidance w = 7: error versus NFE')
axs[1].set_xticks([8, 12, 16, 24, 32, 48], ['8', '12', '16', '24', '32', '48']); axs[1].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
axs[1].legend(loc='upper right', fontsize=13)
axs[1].grid(alpha=.15, which='both')
fig.tight_layout()
save('cfg.png')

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
fig, axs = plt.subplots(1, 4, figsize=(16, 4.4))
for ax, m, title in zip(axs, [spatial, temporal, full, causal],
                        ['Spatial: same frame', 'Temporal: same position', 'Full 3D attention', 'Frame-causal 3D']):
    ax.imshow(m, cmap='Blues', vmin=-.15, vmax=1.15)
    for k in range(1, T):
        ax.axhline(k * P - .5, color='white', lw=2)
        ax.axvline(k * P - .5, color='white', lw=2)
    ax.set_title(title, fontsize=15)
    ax.set_xticks([P * k + P / 2 - .5 for k in range(T)], [f'f{k}' for k in range(T)])
    ax.set_yticks([P * k + P / 2 - .5 for k in range(T)], [f'f{k}' for k in range(T)])
    ax.text(n / 2 - .5, n + 3.6, f'{int(m.sum())} of {n * n} pairs', ha='center', fontsize=13, color='#425b69')
fig.text(.5, -.04, 'Rows: query tokens, columns: keys. 4 latent frames × 6 tokens each.', ha='center', fontsize=13, color='#425b69')
fig.tight_layout()
save('attention_masks.png')

# ---------------------------------------------------------------- 13. resolution-dependent shift
t = np.linspace(0.01, 0.99, 300)
fig, axs = plt.subplots(1, 2, figsize=(14.5, 4.9))
for k, c, name in [(1, BLUE, '256² (reference)'), (2, GREEN, '512²'), (4, GOLD, '1024²')]:
    snr = (1 - t) ** 2 * k ** 2 / t ** 2
    axs[0].semilogy(t, snr, color=c, lw=2.4, label=name)
    ts = shift(t, k)
    axs[1].semilogy(t, (1 - ts) ** 2 * k ** 2 / ts ** 2, color=c, lw=2.4, ls='-' if k == 1 else '--', label=f'{name}, α = {k}')
for ax, title in zip(axs, ['Same t: larger images are less noisy at the coarse scale', 'After shift t ↦ αt / (1 + (α−1)t): curves coincide']):
    ax.set(xlabel='rectified-flow time t', ylabel='SNR after pooling to the 256² grid', title=title)
    ax.title.set_fontsize(14.5)
    ax.legend(loc='upper right', fontsize=13)
    ax.grid(alpha=.15, which='both')
fig.tight_layout()
save('shift_snr.png')

fig, axs = plt.subplots(1, 2, figsize=(14.5, 4.6))
u = np.linspace(1, 0, 31)
for a, c in [(1, BLUE), (3, GREEN), (5, GOLD)]:
    axs[0].plot(np.arange(31), shift(u, a), 'o-', ms=3.5, color=c, lw=2, label=f'shift α = {a}')
    ts = shift(np.linspace(1, 0, 51), a)
    axs[1].hist(ts[:-1], bins=np.linspace(0, 1, 11), histtype='step', lw=2.4, color=c, label=f'α = {a}')
axs[0].set(xlabel='step (30 steps)', ylabel='time t (1 = noise)', title='Shifted grids spend longer near noise')
axs[1].set(xlabel='time t', ylabel='steps in each bin (50 steps)', title='Distribution of 50 sampling steps')
for ax in axs:
    ax.legend(fontsize=13)
    ax.grid(alpha=.15)
fig.tight_layout()
save('shift_schedule.png')

# ---------------------------------------------------------------- 14. caching proxy
ts = shift(np.linspace(1, 0, 51), 3.0)
x = np.random.default_rng(8).standard_normal((2000, 2))
outs = []
for tt, tn in zip(ts[:-1], ts[1:]):
    v = fm_velocity(x, tt)
    outs.append(v)
    x = x + (tn - tt) * v
rel = [float(np.abs(outs[i] - outs[i - 1]).mean() / np.abs(outs[i - 1]).mean()) for i in range(1, len(outs))]
NUMBERS['cache_rel'] = rel
fig, ax = plt.subplots(figsize=(10, 4.6))
ax.bar(np.arange(1, len(outs)), rel, color=[GOLD if r > .1 else BLUE for r in rel])
ax.axhline(.1, color=INK, ls='--', lw=1.3)
ax.text(1, .115, 'threshold: recompute above 10 %', fontsize=13)
ax.set(xlabel='sampling step (50 steps, shift 3)', ylabel='relative change of the velocity',
       title=f'Toy rectified flow: {sum(r <= .1 for r in rel)} of {len(rel)} steps change by ≤ 10 %')
ax.grid(alpha=.15, axis='y')
save('cache.png')

# ---------------------------------------------------------------- 15. noise levels per frame
F, K = 8, 8
full_seq = np.tile(np.linspace(1, 0, K)[:, None], (1, F))
rows = []
for f in range(F):
    for k in np.linspace(1, 0, 3):
        rows.append(np.where(np.arange(F) < f, 0.0, np.where(np.arange(F) == f, k, 1.0)))
ar = np.array(rows)
pyramid = np.array([[np.clip(1 - (r - f) / 4, 0, 1) for f in range(F)] for r in range(F + 5)])
fig, axs = plt.subplots(1, 3, figsize=(15, 4.8))
for ax, m, title in zip(axs, [full_seq, ar, pyramid],
                        ['Full-sequence diffusion', 'Frame-by-frame autoregression', 'Diffusion Forcing: per-frame levels']):
    ax.imshow(m, cmap='Greys', vmin=0, vmax=1, aspect='auto')
    ax.set_title(title, fontsize=15)
    ax.set(xlabel='frame', ylabel='denoising iteration ↓')
    ax.set_xticks(range(F))
    ax.set_yticks([])
fig.text(.5, -.03, 'Black: pure noise, white: clean. Each row is one denoiser call on the whole window.', ha='center', fontsize=13, color='#425b69')
fig.tight_layout()
save('forcing.png')

(Path(__file__).resolve().parent / 'numbers.json').write_text(json.dumps(NUMBERS, indent=1, default=float))
print('plots written; key numbers:')
for k in ['order', 'cfg7']:
    for name, r in NUMBERS[k].items():
        print(k, name, [(int(a), round(b, 3)) for a, b in r])
print('stochastic spread', {k: [round(v, 3) for v in vs] for k, vs in NUMBERS['stochastic_spread'].items()})
print('same noise', {k: [round(v, 3) for v in vs] for k, vs in NUMBERS['same_noise'].items()})
print('cache', round(min(NUMBERS['cache_rel']), 3), round(max(NUMBERS['cache_rel']), 3))
