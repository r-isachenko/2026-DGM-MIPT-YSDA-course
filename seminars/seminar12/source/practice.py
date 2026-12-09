"""Practice cells for Seminar 12. CPU cells are executed by build.py; GPU cells are opt-in."""
CELLS = []


def md(s):
    CELLS.append(dict(cell_type='markdown', metadata={}, source=s.strip().splitlines(True)))


def code(s, cpu=False):
    CELLS.append(dict(cell_type='code', metadata={'tags': ['cpu'] if cpu else []}, execution_count=None,
                      outputs=[], source=s.strip().splitlines(True)))


md('''# Practice · solvers on an exact model, then images and video

Part 1 runs on CPU in seconds and has been executed. It uses an **exact** denoiser for a 2D Gaussian mixture, so every error you see is a solver error.
Part 2 needs a Colab GPU: set `RUN_GPU = True`. It swaps samplers on Stable Diffusion 1.5 with fixed initial noise and samples a short clip with Wan 2.1 T2V 1.3B. GPU results are **not** precomputed; save the executed notebook to keep them.

Before every cell, write down your prediction.''')

md('''## 1 · An exact denoiser and three solvers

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

md('''**Questions.** (a) Estimate the slopes between 32 and 64 calls. (b) Why does Heun lose at 8 calls? (c) Replace `karras` by a grid uniform in σ and rerun: which solver suffers most?''')

md('''## 2 · Same initial noise: ODE versus ancestral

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

md('''## 3 · Video tokens and the time shift

Compute tokens per call from the VAE factors and the patch size, then the shift that keeps the coarse-scale SNR of a reference resolution.''')
code('''def tokens(frames, h, w, t_factor=4, s_factor=8, patch=(1, 2, 2)):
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

md('''## 4 · GPU: swap samplers with fixed noise (Stable Diffusion 1.5)

Fix the initial latent, change only the scheduler and the number of steps. Measure the latent distance to a 100-step DPM-Solver++ reference. Rows are indexed by **steps**: Heun makes about two network calls per step, so compare it at equal calls (Heun at 10 steps ≈ Euler at 20). Predict: which sampler's distance does **not** decrease with more steps?''')
code('''RUN_GPU = False  # set True in a Colab GPU runtime
if RUN_GPU:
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
code('''if RUN_GPU:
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

md('''## 5 · GPU: Wan 2.1 T2V 1.3B — shift and steps

The diffusers example needs about 13 GB of GPU memory (the ~8.2 GB in the Wan README assumes model offloading and T5 on the CPU); an A100/L4 class runtime is comfortable, a T4 may be very slow or fail. Use 33 frames (1 + 4·8) to keep the run short. Compare `flow_shift` 1, 3 and 8 at 20 steps, then 10 versus 30 steps at the best shift.''')
code('''RUN_VIDEO = False
if RUN_GPU and RUN_VIDEO:
    import time, torch
    from diffusers import AutoencoderKLWan, WanPipeline, UniPCMultistepScheduler
    from diffusers.utils import export_to_video
    model_id = 'Wan-AI/Wan2.1-T2V-1.3B-Diffusers'
    vae = AutoencoderKLWan.from_pretrained(model_id, subfolder='vae', torch_dtype=torch.float32)
    wan = WanPipeline.from_pretrained(model_id, vae=vae, torch_dtype=torch.bfloat16)
    wan.enable_model_cpu_offload()
    prompt = 'A red kite flies over a green hill on a windy day, clouds moving fast'
    negative = 'blurry, distorted, static, low quality'
    for shift_value, steps in [(1.0, 20), (3.0, 20), (8.0, 20), (3.0, 10), (3.0, 30)]:
        wan.scheduler = UniPCMultistepScheduler.from_config(wan.scheduler.config, flow_shift=shift_value)
        t0 = time.time()
        frames = wan(prompt=prompt, negative_prompt=negative, height=480, width=832, num_frames=33,
                     num_inference_steps=steps, guidance_scale=5.0,
                     generator=torch.Generator('cpu').manual_seed(0)).frames[0]
        path = f'wan_shift{shift_value:g}_steps{steps}.mp4'
        export_to_video(frames, path, fps=16)
        print(f'shift {shift_value:>3}, {steps} steps: {time.time() - t0:.0f}s -> {path}')
''')
md('''**Hypotheses to check (not precomputed):** a too-small shift should hurt layout and motion; a very large shift should cost fine detail; fewer steps should cost detail before composition. Record what you actually see. Write down the time per denoiser call and compare it with a 512² image step from Part 4.''')
