"""Exact 2D Gaussian-mixture diffusion used by the Seminar 12 plots and CPU practice.

Data: x0 ~ sum_k pi_k N(mu_k, s^2 I).  Variance-exploding corruption x = x0 + sigma * eps.
Because p_sigma is again a Gaussian mixture, the optimal denoiser D(x, sigma) = E[x0 | x]
is known in closed form.  Every sampler error measured with this module is therefore a
pure discretisation (or deliberately injected model) error, never a training error.
"""
import numpy as np

S = 0.12  # component standard deviation
ANG = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
MU = np.stack([2.0 * np.cos(ANG), 2.0 * np.sin(ANG)], 1)
PI = np.full(len(MU), 1 / len(MU))
LABEL = np.array([0, 1, 0, 1, 0, 1])  # two classes for guidance experiments
SIGMA_MAX, SIGMA_MIN = 20.0, 0.004


def denoiser(x, sigma, mu=MU, pi=PI, s=S):
    """E[x0 | x_sigma] for an isotropic Gaussian mixture; x has shape (n, 2)."""
    var = s * s + sigma * sigma
    d2 = ((x[:, None, :] - mu[None]) ** 2).sum(-1)
    logw = np.log(pi)[None] - d2 / (2 * var)
    logw -= logw.max(1, keepdims=True)
    w = np.exp(logw)
    w /= w.sum(1, keepdims=True)
    cond = mu[None] + (s * s / var) * (x[:, None, :] - mu[None])
    return (w[..., None] * cond).sum(1)


def guided_denoiser(x, sigma, w, cls=1):
    """Classifier-free guidance with exact conditional and unconditional denoisers."""
    m = LABEL == cls
    d_c = denoiser(x, sigma, MU[m], np.full(m.sum(), 1 / m.sum()))
    d_u = denoiser(x, sigma)
    return d_u + w * (d_c - d_u)


def sample_data(n, rng):
    k = rng.choice(len(MU), n, p=PI)
    return MU[k] + S * rng.standard_normal((n, 2))


def initial_noise(n, rng):
    return SIGMA_MAX * rng.standard_normal((n, 2))


# ----------------------------------------------------------------------------- schedules
def karras(n, rho=7.0, smin=SIGMA_MIN, smax=SIGMA_MAX):
    r = np.linspace(0, 1, n)
    s = (smax ** (1 / rho) + r * (smin ** (1 / rho) - smax ** (1 / rho))) ** rho
    return np.append(s, 0.0)


def uniform(n, smin=SIGMA_MIN, smax=SIGMA_MAX):
    return np.append(np.linspace(smax, smin, n), 0.0)


def loglinear(n, smin=SIGMA_MIN, smax=SIGMA_MAX):
    return np.append(np.exp(np.linspace(np.log(smax), np.log(smin), n)), 0.0)


# ----------------------------------------------------------------------------- samplers
# Each sampler integrates dx/dsigma = (x - D(x, sigma)) / sigma along the grid `sig`
# (decreasing, last entry 0) and returns (x_final, number_of_denoiser_calls).
def euler(x, sig, D=denoiser, traj=False):
    path = [x]
    for s, s_next in zip(sig[:-1], sig[1:]):
        d = (x - D(x, s)) / s
        x = x + (s_next - s) * d
        path.append(x)
    return (x, len(sig) - 1, np.array(path)) if traj else (x, len(sig) - 1)


def heun(x, sig, D=denoiser, traj=False):
    nfe, path = 0, [x]
    for s, s_next in zip(sig[:-1], sig[1:]):
        d = (x - D(x, s)) / s
        nfe += 1
        x_e = x + (s_next - s) * d
        if s_next > 0:  # second-order correction, skipped on the final jump to sigma = 0
            d2 = (x_e - D(x_e, s_next)) / s_next
            nfe += 1
            x = x + (s_next - s) * 0.5 * (d + d2)
        else:
            x = x_e
        path.append(x)
    return (x, nfe, np.array(path)) if traj else (x, nfe)


def dpmpp_2m(x, sig, D=denoiser, traj=False):
    """DPM-Solver++(2M) for the variance-exploding parameterisation (alpha = 1)."""
    old, h_last, path = None, None, [x]
    lam = lambda s: -np.log(s)
    for i, (s, s_next) in enumerate(zip(sig[:-1], sig[1:])):
        den = D(x, s)
        if s_next == 0:
            x = den
        else:
            h = lam(s_next) - lam(s)
            if old is None:
                d = den
            else:
                r = h_last / h
                d = (1 + 1 / (2 * r)) * den - (1 / (2 * r)) * old
            x = (s_next / s) * x - np.expm1(-h) * d
            h_last = h
        old = den
        path.append(x)
    return (x, len(sig) - 1, np.array(path)) if traj else (x, len(sig) - 1)


def ancestral(x, sig, rng, D=denoiser, eta=1.0, traj=False):
    """Euler ancestral: deterministic step to sigma_down, then fresh noise sigma_up."""
    path = [x]
    for s, s_next in zip(sig[:-1], sig[1:]):
        den = D(x, s)
        up = min(s_next, eta * np.sqrt(max(s_next ** 2 * (s ** 2 - s_next ** 2) / s ** 2, 0)))
        down = np.sqrt(s_next ** 2 - up ** 2)
        x = x + (down - s) * (x - den) / s
        if s_next > 0:
            x = x + up * rng.standard_normal(x.shape)
        path.append(x)
    return (x, len(sig) - 1, np.array(path)) if traj else (x, len(sig) - 1)


def reference(x, D=denoiser):
    """Converged ODE solution from the same initial noise."""
    return heun(x, karras(1500), D)[0]


# ----------------------------------------------------------------------------- metrics
def energy_distance(a, b, rng, m=1500):
    a = a[rng.choice(len(a), min(m, len(a)), replace=False)]
    b = b[rng.choice(len(b), min(m, len(b)), replace=False)]
    dist = lambda p, q: np.sqrt(((p[:, None] - q[None]) ** 2).sum(-1)).mean()
    return 2 * dist(a, b) - dist(a, a) - dist(b, b)


# ----------------------------------------------------------------------------- flow matching view
def fm_velocity(x, t, D=denoiser):
    """Rectified-flow velocity for x_t = (1 - t) x0 + t eps, from the same exact denoiser."""
    if t >= 1:  # pure noise: E[x0 | x_1] is the data mean
        return x - PI @ MU
    sigma = t / (1 - t)
    return (x - D(x / (1 - t), sigma)) / t


def shift(t, alpha):
    """Timestep shift used by SD3 / FLUX / Wan: more steps at high noise when alpha > 1."""
    return alpha * t / (1 + (alpha - 1) * t)
