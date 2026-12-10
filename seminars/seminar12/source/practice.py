"""Practice cells for Seminar 12. CPU cells are executed by build.py; GPU cells are opt-in."""
CELLS = []


def md(s):
    CELLS.append(dict(cell_type='markdown', metadata={}, source=s.strip().splitlines(True)))


def code(s, cpu=False):
    CELLS.append(dict(cell_type='code', metadata={'tags': ['cpu'] if cpu else []}, execution_count=None,
                      outputs=[], source=s.strip().splitlines(True)))


md('''# Practice · what a video model costs

The CPU cells run in seconds and have been executed; they are arithmetic on the published sizes of Wan 2.1 and the other models from the slides.
The GPU cell needs a Colab GPU (set `RUN_GPU = True`); its results are **not** precomputed.
An optional appendix at the end compares ODE solvers on an exact 2D model; the main practice does not depend on it.

Before every cell, write down your prediction:

1. Wan at 480p: full 3D attention has how many times more pairs than per-frame (spatial) attention?
2. With frame-causal attention, what fraction of the full pairs remains?
3. Streaming 7 chunks of 3 latent frames with 4 steps each: how much attention work does a KV cache save compared with recomputing the history at every step?
4. Which single change halves the cost of a Wan clip without touching the solver?
5. (GPU) Without CFG, how much faster is one Wan clip?''')

md('''## 1 · Video tokens and the time shift

Compute tokens per call from the VAE factors and the patch size, then the shift that keeps the coarse-scale SNR of a reference resolution.''')
code('''import numpy as np

def tokens(frames, h, w, t_factor=4, s_factor=8, patch=(1, 2, 2)):
    assert (frames - 1) % t_factor == 0, 'frame count must be 1 + k * t_factor'
    lt, lh, lw = 1 + (frames - 1) // t_factor, h // s_factor, w // s_factor
    return lt // patch[0] * (lh // patch[1]) * (lw // patch[2]), (lt, lh, lw)

def shift(t, alpha):
    return alpha * t / (1 + (alpha - 1) * t)

for name, f, h, w in [('Wan 480p, 81 f', 81, 480, 832), ('Wan 720p, 81 f', 81, 720, 1280), ('Wan 480p, 33 f', 33, 480, 832)]:
    n, shape = tokens(f, h, w)
    print(f'{name:16s} latent {shape} -> {n:6d} tokens, {(n / 4096) ** 2:6.1f}x FLUX-1024 attention pairs')
alpha = np.sqrt((720 * 1280) / (480 * 832))
print(f'720p vs 480p: alpha = sqrt(pixel ratio) = {alpha:.2f}; 3.0 * alpha = {3 * alpha:.2f} (diffusers suggests 3 and 5)')
print('t = 0.5 after shift 1 / 3 / 5:', [round(shift(0.5, a), 3) for a in (1, 3, 5)])
''', True)

md('''## 2 · What one clip costs

Calls = steps × (2 with CFG). Token-calls = calls × tokens per call.''')
code('''for name, steps, cfg, n in [('Wan 2.1 480p, CFG', 50, 2, 32760), ('Wan 2.1 720p, CFG', 50, 2, 75600),
                            ('HunyuanVideo 720p, distilled guidance', 50, 1, 118800),
                            ('LTX-Video 768x512, 20 steps, CFG', 20, 2, 6144)]:
    print(f'{name:38s} {steps * cfg:4d} calls, {steps * cfg * n / 1e6:5.2f} M token-calls')
''', True)

md('''## 3 · The price of full attention

Wan 2.1 at 480p: $T = 21$ latent frames of $S = 30 \\times 52 = 1560$ tokens. Count the query–key pairs of one attention layer for the four masks from the attention slide.''')
code('''T, S = 21, 30 * 52
pairs = {'spatial (per frame)': T * S**2,
         'temporal (same position)': S * T**2,
         'full 3D': (T * S)**2,
         'frame-causal 3D': S**2 * T * (T + 1) // 2}
for name, p in pairs.items():
    print(f'{name:26s} {p / 1e9:7.3f} G pairs   {p / pairs["spatial (per frame)"]:6.2f}x spatial')
print('frame-causal / full =', round(pairs['frame-causal 3D'] / pairs['full 3D'], 3), '= (T + 1) / 2T')
''', True)

md('''## 4 · Why streaming needs a KV cache

A causal student generates the same 21 latent frames as 7 chunks of 3 frames (4 680 tokens each), with 4 denoising steps per chunk. With a KV cache, each step computes queries only for the current chunk and reuses the cached keys and values of earlier chunks. Without a cache, every step reruns the whole history.''')
code('''C, K, steps = 3 * S, 7, 4          # tokens per chunk, chunks, steps per chunk
with_cache = sum(steps * C * (k + 1) * C for k in range(K))
no_cache = sum(steps * ((k + 1) * C)**2 for k in range(K))
clip_4 = steps * (K * C)**2         # bidirectional, whole clip, 4 steps
clip_100 = 100 * (K * C)**2         # bidirectional teacher, 50 steps x 2 for CFG
for name, p in [('causal, KV cache', with_cache), ('causal, recompute history', no_cache),
                ('bidirectional clip, 4 steps', clip_4), ('bidirectional teacher, 100 calls', clip_100)]:
    print(f'{name:34s} {p / 1e9:8.1f} G pairs   {p / with_cache:6.1f}x cache')
print('first frame after', steps, 'calls on', C, 'tokens instead of', 100, 'calls on', K * C)
''', True)
md('''The cache makes the causal student cheaper than the 4-step bidirectional clip and shows the first chunk after four small calls. CausVid and Self Forcing also run one extra pass per chunk to write its clean keys and values into the cache, which adds one more call per chunk.''')

md('''## 5 · GPU (homework): Wan 2.1 T2V 1.3B — shift, guidance and length

The diffusers example needs about 13 GB of GPU memory (the ~8.2 GB in the Wan README assumes model offloading and T5 on the CPU); an A100/L4 class runtime is comfortable, a T4 may be very slow or fail. Three experiments, each printing seconds per transformer call:

1. `flow_shift` 1, 3 and 8 at 20 steps (look at layout and motion);
2. `guidance_scale` 1.0 versus 5.0 with the same seed: without CFG the pipeline should skip the unconditional pass, so expect about half the time;
3. `num_frames` 17, 33 and 49 at 10 steps: compare the growth of seconds per call with N and N².''')
code('''RUN_GPU = False  # set True in a Colab GPU runtime
if RUN_GPU:
    import time, torch
    from diffusers import AutoencoderKLWan, WanPipeline, UniPCMultistepScheduler
    from diffusers.utils import export_to_video
    model_id = 'Wan-AI/Wan2.1-T2V-1.3B-Diffusers'
    vae = AutoencoderKLWan.from_pretrained(model_id, subfolder='vae', torch_dtype=torch.float32)
    wan = WanPipeline.from_pretrained(model_id, vae=vae, torch_dtype=torch.bfloat16)
    wan.enable_model_cpu_offload()
    prompt = 'A red kite flies over a green hill on a windy day, clouds moving fast'
    negative = 'blurry, distorted, static, low quality'

    def sample(shift_value=3.0, steps=20, cfg=5.0, frames=33):
        wan.scheduler = UniPCMultistepScheduler.from_config(wan.scheduler.config, flow_shift=shift_value)
        t0 = time.time()
        out = wan(prompt=prompt, negative_prompt=negative, height=480, width=832, num_frames=frames,
                  num_inference_steps=steps, guidance_scale=cfg, generator=torch.Generator('cpu').manual_seed(0)).frames[0]
        dt = time.time() - t0
        path = f'wan_shift{shift_value:g}_steps{steps}_cfg{cfg:g}_f{frames}.mp4'
        export_to_video(out, path, fps=16)
        print(f'shift {shift_value:>3}, {steps} steps, cfg {cfg}, {frames} frames: {dt:.0f}s, '
              f'{dt / (steps * (2 if cfg > 1 else 1)):.2f}s per call -> {path}')

    for a in [1.0, 3.0, 8.0]:
        sample(shift_value=a)
    for cfg in [1.0, 5.0]:
        sample(cfg=cfg)
    for frames in [17, 33, 49]:
        sample(steps=10, frames=frames)
''')
md('''**Hypotheses to check (not precomputed):** a too-small shift should hurt layout and motion; a very large shift should cost fine detail; without CFG a call should cost the same, but there are half as many calls. Seconds per call include VAE decoding and offloading, so treat them as rough.''')
md('''# Appendix · samplers on an exact model (optional)

These cells come from the earlier ODE-sampler version of the seminar. They use an **exact** denoiser for a 2D Gaussian mixture, so every error is a solver error. Predict first: at 8 calls, which solver is worst? From 32 to 64 calls, by what factor does each error drop? With ancestral sampling, what share of samples ends in the same mode as the ODE?''')

md('''## A1 · An exact denoiser and three solvers

All solvers below integrate the same ODE, $dx/d\\sigma = (x - D(x,\\sigma))/\\sigma$, on a decreasing grid ending at $\\sigma = 0$. Count denoiser calls, not steps.''')
code('''import numpy as np

S = 0.12
ANG = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
MU = np.stack([2 * np.cos(ANG), 2 * np.sin(ANG)], 1)

def denoiser(x, sigma, mu=MU, s=S):
    """E[x0 | x] for x = x0 + sigma * eps and an equal-weight Gaussian mixture."""
    var = s * s + sigma * sigma
    logw = -((x[:, None] - mu[None]) ** 2).sum(-1) / (2 * var)
    w = np.exp(logw - logw.max(1, keepdims=True)); w /= w.sum(1, keepdims=True)
    return (w[..., None] * (mu[None] + s * s / var * (x[:, None] - mu[None]))).sum(1)

def karras(n, smin=0.004, smax=20.0, rho=7.0):
    r = np.linspace(0, 1, n)
    return np.append((smax ** (1 / rho) + r * (smin ** (1 / rho) - smax ** (1 / rho))) ** rho, 0.0)

def euler(x, sig, D=denoiser):
    for s, sn in zip(sig[:-1], sig[1:]):
        x = x + (sn - s) * (x - D(x, s)) / s
    return x, len(sig) - 1

def heun(x, sig, D=denoiser):
    nfe = 0
    for s, sn in zip(sig[:-1], sig[1:]):
        d = (x - D(x, s)) / s; nfe += 1
        if sn == 0:
            x = x + (sn - s) * d
        else:
            xe = x + (sn - s) * d
            d2 = (xe - D(xe, sn)) / sn; nfe += 1
            x = x + (sn - s) * (d + d2) / 2
    return x, nfe

def dpmpp_2m(x, sig, D=denoiser):
    old = h_last = None
    for s, sn in zip(sig[:-1], sig[1:]):
        den = D(x, s)
        if sn == 0:
            x = den
        else:
            h = np.log(s / sn)
            r = None if old is None else h_last / h
            d = den if old is None else (1 + 1 / (2 * r)) * den - 1 / (2 * r) * old
            x = (sn / s) * x - np.expm1(-h) * d
            h_last = h
        old = den
    return x, len(sig) - 1

rng = np.random.default_rng(0)
x_T = 20.0 * rng.standard_normal((2000, 2))
ref = heun(x_T, karras(1500))[0]
err = lambda x: np.sqrt(((x - ref) ** 2).sum(1)).mean()
print(' NFE   Euler    Heun   DPM++2M')
for n in [8, 12, 16, 24, 32, 64]:
    xh, nh = heun(x_T, karras(n // 2 + 1))
    print(f'{n:4d}  {err(euler(x_T, karras(n))[0]):.4f}  {err(xh):.4f}  {err(dpmpp_2m(x_T, karras(n))[0]):.4f}   (Heun: {nh} calls)')
''', True)

md('''**Questions.** (a) Estimate the slopes between 32 and 64 calls. (b) Why does Heun lose at 8 calls? (c) Which solver suffers most from a grid uniform in σ? Run the next cell.''')
code('''uniform = lambda n: np.append(np.linspace(20.0, 0.004, n), 0.0)
loglin = lambda n: np.append(np.exp(np.linspace(np.log(20.0), np.log(0.004), n)), 0.0)
print('12 calls (Heun: 13)   Euler    Heun   DPM++2M')
for name, grid in [('Karras', karras), ('uniform in log sigma', loglin), ('uniform in sigma', uniform)]:
    print(f'{name:21s} {err(euler(x_T, grid(12))[0]):.3f}  {err(heun(x_T, grid(7))[0]):.3f}  {err(dpmpp_2m(x_T, grid(12))[0]):.3f}')
''', True)

md('''## A2 · Same initial noise: ODE versus ancestral

An ODE sampler is a deterministic map noise → sample. An ancestral sampler injects fresh noise at every step.''')
code('''def ancestral(x, sig, rng, D=denoiser):
    for s, sn in zip(sig[:-1], sig[1:]):
        den = D(x, s)
        up = np.sqrt(max(sn ** 2 * (s ** 2 - sn ** 2) / s ** 2, 0.0)); down = np.sqrt(sn ** 2 - up ** 2)
        x = x + (down - s) * (x - den) / s
        if sn > 0:
            x = x + up * rng.standard_normal(x.shape)
    return x

mode = lambda x: np.argmin(((x[:, None] - MU[None]) ** 2).sum(-1), 1)
for n in [10, 40, 160]:
    xo = euler(x_T, karras(n))[0]
    xa = ancestral(x_T, karras(n), np.random.default_rng(1))
    print(f'{n:4d} steps | ODE: distance {err(xo):.3f}, same mode {np.mean(mode(xo) == mode(ref)):.2f}'
          f' | ancestral: distance {err(xa):.3f}, same mode {np.mean(mode(xa) == mode(ref)):.2f}')
''', True)

md('''## A3 · Guidance makes the field sharp

Classifier-free guidance on the toy: the "condition" keeps three of the six modes. The guided denoiser is $D_u + w(D_c - D_u)$. Each solver is compared with a 2000-step reference at the same $w$.''')
code('''LABEL = np.array([0, 1, 0, 1, 0, 1])
def guided(w, cls=1):
    mu_c = MU[LABEL == cls]
    return lambda x, s: denoiser(x, s) + w * (denoiser(x, s, mu_c) - denoiser(x, s))

xg = x_T[:1000]
for w in [1, 3, 7]:
    D = guided(w)
    ref_w = heun(xg, karras(2000), D)[0]
    e = lambda x: np.sqrt(((x - ref_w) ** 2).sum(1)).mean()
    print(f'w = {w}:', ' | '.join(
        f'{n}: Euler {e(euler(xg, karras(n), D)[0]):.3f}, 2M {e(dpmpp_2m(xg, karras(n), D)[0]):.3f}'
        for n in [12, 16, 24, 32]))
''', True)

md('''## A4 · Does the time shift help a 2D model?

Rectified flow on the same toy: $x_t = (1-t)x_0 + t\\epsilon$, velocity $v = (x_t - D)/t$ with $\\sigma = t/(1-t)$. Euler in $t$ on a grid shifted by $\\alpha$.''')
code('''def fm_velocity(x, t):
    if t >= 1:
        return x - MU.mean(0)
    return (x - denoiser(x / (1 - t), t / (1 - t))) / t

def fm_euler(x, ts):
    for t, tn in zip(ts[:-1], ts[1:]):
        x = x + (tn - t) * fm_velocity(x, t)
    return x

eps = np.random.default_rng(2).standard_normal((2000, 2))
grid = lambda n, a: shift(np.linspace(0.999, 0, n + 1), a)
ref_fm = fm_euler(eps, grid(4000, 1.0))
print('shift   8 steps  12 steps  24 steps  48 steps')
for a in [0.5, 1, 3, 5]:
    print(f'{a:5}', '  '.join(f'{np.sqrt(((fm_euler(eps, grid(n, a)) - ref_fm) ** 2).sum(1)).mean():8.3f}' for n in (8, 12, 24, 48)))
''', True)
md('''A 2D point has no redundant neighbours, and the mode is chosen at medium noise, so pushing steps toward noise does not pay off here. The shift compensates for many correlated tokens; it is not a universal improvement.''')

md('''## A5 · GPU (homework): swap samplers with fixed noise (Stable Diffusion 1.5)

Fix the initial latent, change only the scheduler and the number of steps. Measure the latent distance to a 100-step DPM-Solver++ reference. Rows are indexed by **steps**: Heun makes about two network calls per step, so compare it at equal calls (Heun at 10 steps ≈ Euler at 20). Predict: which sampler's distance does **not** decrease with more steps? Note that a DPM++ reference slightly favours the DPM family. The image-grid cell after it is optional.''')
code('''RUN_SD = False  # set True in a Colab GPU runtime
if RUN_SD:
    import time, torch
    from diffusers import (StableDiffusionPipeline, DDIMScheduler, EulerDiscreteScheduler, HeunDiscreteScheduler,
                           DPMSolverMultistepScheduler, UniPCMultistepScheduler, EulerAncestralDiscreteScheduler)
    pipe = StableDiffusionPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-v1-5', torch_dtype=torch.float16).to('cuda')
    pipe.set_progress_bar_config(disable=True)
    base = pipe.scheduler.config
    samplers = {
        'DDIM': lambda: DDIMScheduler.from_config(base),
        'Euler': lambda: EulerDiscreteScheduler.from_config(base),
        'Euler Karras': lambda: EulerDiscreteScheduler.from_config(base, use_karras_sigmas=True),
        'Heun Karras': lambda: HeunDiscreteScheduler.from_config(base, use_karras_sigmas=True),
        'DPM++ 2M Karras': lambda: DPMSolverMultistepScheduler.from_config(base, algorithm_type='dpmsolver++', solver_order=2, use_karras_sigmas=True),
        'UniPC': lambda: UniPCMultistepScheduler.from_config(base),
        'Euler ancestral': lambda: EulerAncestralDiscreteScheduler.from_config(base),
    }
    prompt = 'a ceramic teapot on a wooden table, studio photo'
    z = torch.randn((1, 4, 64, 64), generator=torch.Generator('cpu').manual_seed(0)).to('cuda', torch.float16)

    def run(name, steps, out='latent'):
        pipe.scheduler = samplers[name]()
        g = torch.Generator('cuda').manual_seed(1)
        return pipe(prompt, num_inference_steps=steps, guidance_scale=7.5, latents=z.clone(), generator=g, output_type=out).images

    ref = run('DPM++ 2M Karras', 100)
    for name in samplers:
        row = []
        for steps in [10, 20, 40]:
            t0 = time.time(); lat = run(name, steps); dt = time.time() - t0
            row.append(f'{steps}: {(lat - ref).float().pow(2).mean().sqrt().item():.3f} ({dt:.1f}s)')
        print(f'{name:16s}', ' | '.join(row))
''')
code('''if RUN_SD:
    from PIL import Image
    names, steps = ['Euler', 'Euler Karras', 'DPM++ 2M Karras', 'Euler ancestral'], [6, 12, 25]
    tiles = [[run(n, k, 'pil')[0].resize((256, 256)) for k in steps] for n in names]
    grid = Image.new('RGB', (256 * len(steps), 256 * len(names)), 'white')
    for i, row in enumerate(tiles):
        for j, im in enumerate(row):
            grid.paste(im, (256 * j, 256 * i))
    grid.save('seminar12_sampler_grid.png'); display(grid)
    print('rows:', names, '| columns: steps', steps)
''')

