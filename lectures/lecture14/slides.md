---
theme: ../theme
layout: default
title: "Deep Generative Models — Lecture 14"
author: Roman Isachenko
aspectRatio: 16/9
canvasWidth: 1280
colorSchema: light
fonts:
  sans: Arial
  serif: Georgia
  mono: Menlo
  provider: none
transition: none
drawings:
  enabled: true
  persist: false
  presenterOnly: false
  syncAll: true
favicon: "data:,"
download: false
info: false
clicks: 0
id: deep-generative-models
class: cover
---

<div class="cover-kicker">MIPT & YSDA · AUTUMN 2026</div>

# Deep Generative Models

<div class="cover-lecture">Lecture 14</div>

Roman Isachenko

<div class="cover-institute">Moscow Institute of Physics and Technology<br>Yandex School of Data Analysis</div>

---
clicks: 0
id: recap-of-previous-lecture-9
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Independent Token-wise Forward Process

$$
\bX_t=[\bx_t^1,\ldots,\bx_t^m]\in\{0,1\}^{K\times m},\qquad \bone^\top\bx_t^i=1.
$$

Column $\bx_t^i$ is the one-hot vector for the token at position $i$ in a sequence of length $m$.

We assume that tokens take independent Markov steps given $\bX_{t-1}$ and that all positions share $\bQ_t$.

$$
q(\bX_t|\bX_{t-1})=\prod_{i=1}^m q(\bx_t^i|\bx_{t-1}^i)=\Cat(\bQ_t\bX_{t-1})
$$

</div>

<div class="columns">
<div>

## Conditioned Reverse Distribution

$$
q(\bX_{t-1}|\bX_t,\bX_0)=\prod_{i=1}^m q(\bx_{t-1}^i|\bx_t^i,\bx_0^i).
$$

Both $q(\bX_t|\bX_0)$ and $q(\bX_{t-1}|\bX_t,\bX_0)$ factorize over positions.

</div>

<div>

## Reverse Model for Sequence

$$
\pt(\bX_{t-1}|\bX_t)=\prod_{i=1}^m\pt(\bx_{t-1}^i|{\color{#8854c0}\bX_t}).
$$

Each factor $\pt(\bx_{t-1}^i|{\color{#8854c0}\bX_t})$ conditions on the entire noisy sequence ${\color{#8854c0}\bX_t}$.

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a></div>

---
clicks: 0
id: recap-absorbing-diffusion
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Absorbing Diffusion: Forward Process

$$
\begin{aligned}
\bQ_t&=(1-\beta_t)\bI+\beta_t\be_m\bone^\top,\qquad\bar\alpha_t=\prod_{s=1}^t(1-\beta_s),\\
\bQ_{1:t}&=\bar\alpha_t\bI+(1-\bar\alpha_t)\be_m\bone^\top.
\end{aligned}
$$

Each position is either still clean or already masked:

$$
q(\bx_t|\bx_0)=\bar\alpha_t[\bx_t=\bx_0]+(1-\bar\alpha_t)[\bx_t=\be_m]
$$

</div>

<div class="block">

## Conditioned reverse distribution

Given $\bx_t=\be_m$, the probability that the first mask occurred at step $t$ is

$$
\rho_t
=\frac{\bbP(\text{first masked at }t)}{\bbP(\text{masked by }t)}
=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t}.
$$

$$
q(\bx_{t-1}|\bx_t,\bx_0)
=\Cat\bigl(\rho_t\,\bx_0+(1-\rho_t)\,\bx_t\bigr).
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a> · <a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a></div>

---
clicks: 0
id: recap-sequence-denoising-objective
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Objective: $\cL_t$ term

$$
\begin{aligned}
&\KL\left(q(\bX_{t-1}|\bX_t,\bX_0)\,\|\,\pt(\bX_{t-1}|\bX_t)\right)\\
&=\sum_{i=1}^m\KL\left(q(\bx_{t-1}^i|\bx_t^i,\bx_0^i)\|\pt(\bx_{t-1}^i|\bX_t)\right).
\end{aligned}
$$

</div>

<div class="block">

## Masked-token loss from the ELBO

With a reverse model that copies visible tokens and matches the unmasking probability, the absorbing ELBO weights the cross-entropy for each masked position's original token by $\rho_t$.

$$
\cL_t=\bbE_{q(\bX_t|\bX_0)}\!\left[
\rho_t\sum_{i=1}^m[\bx_t^i=\be_m]\,\big[-\log\pt(\bx_0^i|\bX_t)\big]
\right].
$$

Training estimates this expectation with one draw of $\bX_t$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a> · <a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a></div>

---
clicks: 0
id: recap-block-diffusion
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Autoregression over Blocks

Split $m$ positions into $B$ consecutive blocks $I_b$ of size $s$. The tokens $\bX_0^{I_b}$ follow the clean prefix $\bX_0^{<b}$.

$$
\pt(\bX_0)=\prod_{b=1}^{B}
\underbrace{\pt\bigl(\bX_0^{I_b}\mid\bX_0^{<b}\bigr)}_{\text{masked diffusion within block }b}
$$

We generate token by token at $s=1$ and denoise the full sequence at $s=m$.

</div>
<div class="block">

## Sampling

1. Place $s$ masks after the prompt. For $t=T,\ldots,1$, predict in parallel from the prefix and noisy block.
2. Fill masks independently with probability $\rho_t$. Draw tokens from their predictions. Copy visible tokens.
3. Append the completed block to the prefix. Repeat until the end-of-sequence token or the length limit.

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025</a></div>

---
clicks: 0
id: recap-masked-diffusion-language-model
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Masked diffusion language model (MDLM)

Draw $\bX_0\sim\pd$, $\lambda\sim\Uniform(0,1)$. Mask each token independently with probability $\lambda$ to obtain $\bX_\lambda$.

The optimal clean-token predictor only needs the visible tokens and their positions.

$$
\cL_{\mathrm{MDLM}}=
\bbE_{\bX_0,\,\lambda,\,\bX_\lambda}\!\left[
\frac{1}{\lambda}\sum_{i:\,\bx_\lambda^i=\be_m}
\big[-\log\pt(\bx_0^i\mid\bX_\lambda)\big]\right].
$$

</div>
<div class="block">

## A connection between training objectives

With independent masking and a **time-independent predictor**, the continuous masked-diffusion objective equals the average autoregressive loss over **uniformly random token orders**.

$$
\cL_{\mathrm{MDLM}}=
\bbE_{\bX_0,\,\pi}\sum_{j=1}^{m}
\big[-\log\pt(\bx_0^{\pi_j}\mid\bX_0^{\pi_{<j}})\big].
$$

$\bX_0^{\pi_{<j}}$ contains the tokens revealed before step $j$ together with their original positions.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a> · <a href="https://arxiv.org/abs/2406.03736">Ou J. et al. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data, 2024</a></div>

---
clicks: 0
id: recap-mdlm-sampling
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## How Many Masks Does One Step Reveal?

Choose a reverse step from mask rate $\lambda$ to $\lambda'$, with $0\leq\lambda'<\lambda\leq1$.

$$
\underbrace{\bbP(\bx_{\lambda'}^i=\be_m\mid\bx_\lambda^i=\be_m)}_{\text{stay masked}}
=\frac{\lambda'}{\lambda},
\qquad
\underbrace{\bbP(\bx_{\lambda'}^i\ne\be_m\mid\bx_\lambda^i=\be_m)}_{\text{reveal}}
=1-\frac{\lambda'}{\lambda}.
$$

A coarser grid saves model calls by drawing more tokens per pass from the same context.

</div>

<div class="block">

## Which Masked Position Should We Fill Next?

LLaDA uses confidence to choose which positions to fill next.

The denoiser sees <code>We flew to [MASK] York [MASK]</code>. Suppose this step must fill **one** position.

| Masked position | Candidate | Model probability (illustrative) |
|---|---|---|
| Before <code>York</code> | <code>New</code> | 0.94 |
| After <code>York</code> | <code>City</code> | 0.55 |

A random choice gives each position probability $1/2$. **Low-confidence remasking** keeps the more confident candidate, **New**. The next pass predicts the last word from <code>We flew to New York [MASK]</code>.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a> · <a href="https://arxiv.org/abs/2502.09992">Nie S. et al. Large Language Diffusion Models, 2025</a></div>

---
clicks: 0
id: outline
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Distilling the Sampler<br>Consistency Models<br>Distribution Matching</div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 0
id: outline-diffusion-model-distillation
section: "Diffusion Model Distillation"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub"><strong>Distilling the Sampler</strong><br>Consistency Models<br>Distribution Matching</div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 3
id: setup-where-pf-ode-solvers-floor
class: theorems
---

# The cost of sampling with the probability flow ODE

Forward diffusion $d\bx=\bff(\bx,t)\,dt+g(t)\,d\bw$ gradually transforms data ($p_0=\pd$) into noise ($p_T$).

<div class="block" v-click="1">

## From noise back to data with the probability flow ODE

$$
d\bx=\left[\bff(\bx,t)-\tfrac12 g^2(t)\,\bs(\bx,t)\right]dt,
\qquad \bs(\bx,t)=\nabla_{\bx}\log p_t(\bx).
$$

With the exact score, this deterministic flow has the same density $p_t$ as the diffusion at every time. Draw $\bx_T\sim p_T$ and solve backward to obtain $\bx_0\sim\pd$.

</div>

<div class="block" v-click="2">

## What changes when we take fewer steps?

For $N$ equal steps from $T$ to $0$, set $h=T/N$. Euler needs one score estimate per step.

$$
\bx_{t-h}\approx\bx_t-h\underbrace{\left[\bff(\bx_t,t)-\tfrac12 g^2(t)\,\bs_{\btheta}(\bx_t,t)\right]}_{\text{velocity at the start of the step}}.
$$

Halving $N$ halves the number of network calls and doubles $h$. Euler follows the same tangent for twice as long, so it can miss a bend in the trajectory.

A higher-order solver, DPM-Solver, used **10–20 network calls** per CIFAR-10 image.

</div>

<div class="takeaway" v-click="3">

Can we learn to generate samples of comparable quality in **1–4 network calls**?

</div>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a> · <a href="https://arxiv.org/abs/2206.00927">Lu C. et al. DPM-Solver, 2022</a></div>

---
clicks: 2
id: guidance-cost-per-step
class: theorems
---

# The cost of classifier-free guidance

Each Euler step of the PF-ODE needs **one score estimate**. Classifier-free guidance (CFG) combines **two predictions**, with and without the prompt $\by$. For Gaussian noise with standard deviation $\sigma(t)>0$,

$$
\hat{\bepsilon}_{\bphi}^{\gamma}(\bx_t,t,\by)
=(1-\gamma)\,\bepsilon_{\bphi}(\bx_t,t,\varnothing)
+\gamma\,\bepsilon_{\bphi}(\bx_t,t,\by),
\qquad
\bs_{\bphi}^{\gamma}=-\frac{\hat{\bepsilon}_{\bphi}^{\gamma}}{\sigma(t)}.
$$

<div v-click="1" style="text-align:center;margin-top:18px">

“A red fox sitting in fresh snow…” &nbsp; Same seed and 50 steps. Only the guidance scale $\gamma$ changes.

<div style="display:grid;grid-template-columns:repeat(5,1fr);margin:12px auto 0;width:1040px">
<div>

$\gamma=0$

</div>
<div>

$\gamma=1$

</div>
<div>

$\gamma=3$

</div>
<div>

$\gamma=7.5$

</div>
<div>

$\gamma=15$

</div>
</div>
<img src="/figs/cfg-fox.jpg" alt="Five DDIM samples at increasing guidance scales, from an unrelated scene to an increasingly vivid red fox in the snow." style="display:block;width:1040px;height:208px;margin:auto" />
</div>

<div class="takeaway" v-click="2">

Can we learn the guided prediction in **one network call** while keeping control over $\gamma$?

</div>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a> · <a href="https://arxiv.org/abs/2207.12598">Ho J., Salimans T. Classifier-Free Diffusion Guidance, 2022</a><br><a href="https://github.com/nipunbatra/generative/blob/main/lectures/lecture4/figures/film/sd/guidance.jpg">Batra, Diffusion models, 2026. Stable Diffusion v1.5, seed 1, 50 DDIM steps.</a> · <a href="https://arxiv.org/abs/2010.02502">Song J., Meng C., Ermon S. Denoising Diffusion Implicit Models, 2020</a></div>

<!-- Euler needs one score per step. Since both branches use the same noise standard deviation, combining scores is equivalent to combining noise predictions and dividing by -sigma(t). The images illustrate the effect of guidance at a fixed step count. They were sampled with DDIM, which also needs one noise estimate per step. At gamma = 0 or 1 only one branch is needed. At gamma = 7.5 both predictions contribute. They may share a batch, so twice the evaluations need not mean twice the latency. The full prompt is “a red fox sitting in fresh snow, soft morning light, wildlife photograph”. Return to it when comparing latent consistency samples. -->

---
clicks: 3
id: guidance-distillation
class: theorems
---

# Guidance distillation

For a training pair $(\bx_0,\by)$, use $\bepsilon\sim\cN(0,\bI)$ to construct $\bx_t$. Give the student an independently sampled guidance scale $\gamma$. What should it predict if we change only $\gamma$?

<div class="block" v-click="1">

## DDPM simple loss

$$
\cL_{\text{simple}}(\btheta)=\bigl\|\bepsilon_{\btheta}(\bx_t,t,\by,\gamma)-{\color{teal}\bepsilon}\bigr\|_2^2.
$$

The sampled noise $\bepsilon$ is independent of $\gamma$, so the student can minimize this loss while ignoring $\gamma$.

</div>
<div class="block" v-click="2">

## Match the frozen teacher's guided prediction

$$
\cL(\btheta)=\Bigl\|\bepsilon_{\btheta}(\bx_t,t,\by,\gamma)-
\underbrace{{\color{teal}\bigl[(1-\gamma)\,\bepsilon_{\bphi}(\bx_t,t,\varnothing)+\gamma\,\bepsilon_{\bphi}(\bx_t,t,\by)\bigr]}}_{\hat{\bepsilon}_{\bphi}^{\gamma}(\bx_t,t,\by)}
\Bigr\|_2^2.
$$

When the teacher's two predictions differ, the target depends on $\gamma$ even at a fixed $\bx_t$.

</div>
<div class="takeaway" v-click="3">

The student gives the guided prediction in **one call per step**. Can we also take fewer steps?

</div>

<div class="source"><a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020</a> · <a href="https://arxiv.org/abs/2210.03142">Meng C. et al. On Distillation of Guided Diffusion Models, 2023</a></div>

<!-- Draw gamma uniformly over the desired range, independently of the training pair, time and noise. Consider two scales for the same noisy training example. Simply adding gamma as an input leaves the DDPM simple-loss target unchanged. Under squared error the population optimum is the conditional mean of the added noise given x_t, t and y, which is unchanged by conditioning on independent gamma. The distillation target combines two teacher predictions at that point. The student learns this combination in one call. No reverse trajectory is required. This is the first stage of Meng et al., expressed as a per-example squared loss in noise space. Their weighted clean-sample regression corresponds to a time-dependent weight in this parameterization. The course convention is gamma = 1 + w. Only the student is updated. -->

---
clicks: 3
id: setup-shortcut-networks
class: theorems
---

# From one call per step to one call per sample

Fix the prompt and guidance scale. From each noise draw $\bz=\bx_T\sim p_T$, the teacher follows its PF-ODE to a single image $\color{teal}\bx^\star(\bz)$.

<table class="shortcut-samplers">
<thead><tr><th>Sampler</th><th>Input</th><th>Computation</th><th>Output</th></tr></thead>
<tbody>
<tr>
<th>Teacher (PF-ODE)</th>
<td>

$\bz$

</td>
<td>

$\longrightarrow \bx_{T-h} \longrightarrow \bx_{T-2h} \longrightarrow \cdots \longrightarrow$

</td>
<td>

$\color{teal}\bx^\star(\bz)$

</td>
</tr>
<tr v-click="1">
<th>Student network</th>
<td>

$\bz$

</td>
<td>

$\xrightarrow{\qquad\text{one network call}\qquad}$

</td>
<td>

$\bG_{\btheta}(\bz)$

</td>
</tr>
</tbody>
</table>

<div v-click="1">

The student takes the same noise and predicts the **final image** in one call.

</div>
<div class="block" v-click="2">

## Direct distillation

Save each pair $(\bz,{\color{teal}\bx^\star(\bz)})$. Train the student to reproduce the teacher's image for that noise.

$$
\cL(\btheta)=\bbE_{\bz\sim p_T}\Bigl[\bigl\|\bG_{\btheta}(\bz)-{\color{teal}\bx^\star(\bz)}\bigr\|_2^2\Bigr].
$$

</div>
<div class="takeaway" v-click="3">

What changes if we replace the teacher's target $\color{teal}\bx^\star(\bz)$ with the original clean image $\bx_0$?

</div>

<style>
.shortcut-samplers :is(th, td):nth-child(3) { text-align: center; }
</style>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a><br><a href="https://arxiv.org/abs/2101.02388">Luhman E., Luhman T. Knowledge Distillation in Iterative Generative Models for Improved Sampling Speed, 2021</a></div>

<!-- Guidance distillation gave us one guided prediction per step. Here one call must produce the finished sample. Hold the solver, prompt and guidance scale fixed. For each draw of z the teacher then produces a deterministic target. The squared error illustrates paired regression. A denoiser trained to predict the original clean image also uses squared error. At pure noise, what information does the input give about each target? -->

---
clicks: 3
id: direct-distillation-target
class: theorems
---

# Denoising and direct distillation use different targets

Suppose a fox faces left ($x_0=-1$) or right ($x_0=+1$) with equal probability. At zero signal-to-noise ratio, the input $z=x_T\sim\cN(0,1)$ is independent of $x_0$.

<div class="block" v-click="1">

## Denoising with the original image $x_0$ as the target

$$
\bbE_{x_0,z}\bigl[(G_\theta(z)-x_0)^2\bigr]
\qquad\Longrightarrow\qquad
G^*(z)=\bbE[x_0\mid z]=0.
$$

The MSE-optimal denoiser returns $0$, which never occurs in the data.

</div>
<div class="block" v-click="2">

## Direct distillation with the teacher's image $x^\star(z)$ as the target

A deterministic teacher gives one target per seed. Suppose it chooses $x^\star(z)=\operatorname{sign}(z)$.

$$
\bbE_z\bigl[(G_\theta(z)-{\color{teal}x^\star(z)})^2\bigr]
\qquad\Longrightarrow\qquad
G^*(z)={\color{teal}\operatorname{sign}(z)}.
$$

</div>
<div class="takeaway" v-click="3">

The student now recovers both poses. But each new pair $(z,x^\star(z))$ requires a **full teacher trajectory**. Can we train on a shorter segment?

</div>

<div class="source"><a href="https://arxiv.org/abs/2101.02388">Luhman E., Luhman T. Knowledge Distillation in Iterative Generative Models for Improved Sampling Speed, 2021</a> · <a href="https://arxiv.org/abs/2202.00512">Salimans T., Ho J. Progressive Distillation for Fast Sampling of Diffusion Models, 2022</a></div>

<!-- The two-point illustration uses the population optimum and an unrestricted predictor. The sign of a standard Gaussian splits the probability equally and z=0 has probability zero. Here the signal coefficient vanishes exactly. In the later VE example the initial noise only approximates the terminal distribution at large finite T. A full deterministic sampler gives one target per seed. The paired MSE illustrates the principle. We will revisit these same two poses when asking whether the pairing itself matters. A fresh target costs as many teacher calls as generating a complete image. What if we ask the student to reproduce just two teacher steps at a time? -->

---
clicks: 3
id: progressive-distillation
class: theorems
---

# Progressive distillation

Draw a noisy training image $\bx_t\sim q(\bx_t\mid\bx_0)$. Run just **two DDIM steps** to get a target.

<div class="block" v-click="1">

## Two teacher steps

Take consecutive times $t>u>s$ on the teacher's grid. The teacher predicts at $t$ and again at $u$.

$$
\bx_t \xrightarrow{\quad\text{DDIM}\quad} \bx_u
      \xrightarrow{\quad\text{DDIM}\quad} {\color{teal}\bx_s^\star}
$$

</div>
<div class="block" v-click="2">

## One student step

Start from the same $\bx_t$. Train the student to reach $\hat{\bx}_s\approx{\color{teal}\bx_s^\star}$ without computing $\bx_u$.

$$
\bx_t \xrightarrow{\qquad\qquad\text{DDIM}\qquad\qquad} \hat{\bx}_s
$$

</div>
<div class="takeaway" v-click="3">

The student takes half as many steps. Freeze it and use it as the next teacher.

$$
64\ \text{steps}\ \longrightarrow\ 32\ \longrightarrow\ 16\ \longrightarrow\ 8\ \longrightarrow\ 4.
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2202.00512">Salimans T., Ho J. Progressive Distillation for Fast Sampling of Diffusion Models, 2022</a> · <a href="https://arxiv.org/abs/2210.03142">Meng C. et al. On Distillation of Guided Diffusion Models, 2023</a></div>

<!-- We can use the model trained by guidance distillation as the first teacher. Keep the prompt and guidance scale fixed throughout both paths. At each stage initialize a copy of the teacher as the student. Sample a start time from the coarser grid and noise a training image to that time. The teacher recomputes its denoising prediction at u. The intermediate state never enters the student. The number of parameters can stay the same. The schedule here is an example. We trained on short segments. Suppose we already have the full noise–image pairs from direct distillation. Could we use those pairs to make the sampling trajectories straighter? -->

---
clicks: 2
id: reflow-endpoint-pairs
class: theorems
---

# Reflow uses the teacher's endpoint pairs

Return to the noise–image pairs from direct distillation. In rectified flow time, noise $\bx_0=\bz$ is the start at $t=0$ and the teacher's image $\bx_1=\bx^\star(\bz)$ is the endpoint at $t=1$.

<img src="/figs/reflow-paths.svg" alt="Curved teacher trajectories and straight training paths joining the same noise and data endpoints. The highlighted pair is identical in both panels." style="display:block;width:1080px;height:auto;margin:12px auto" />

<div v-click="1">

**Reflow** replaces independent noise and data draws with these pairs. The velocity loss stays the same.

$$
\bx_t=(1-t)\bx_0+t\bx_1,\qquad
\cL=\bigl\|\bv_{\btheta}(\bx_t,t)-({\color{teal}\bx_1-\bx_0})\bigr\|^2,\qquad t\sim\Uniform[0,1].
$$

</div>
<div class="takeaway" v-click="2">

Straighter sampling trajectories can reduce the error of large steps. **InstaFlow** applies reflow before distilling the resulting flow into a one-step generator.

</div>

<div class="source"><a href="https://arxiv.org/abs/2209.03003">Liu X., Gong C., Liu Q. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow, 2022</a> · <a href="https://arxiv.org/abs/2309.06380">Liu X. et al. InstaFlow, 2023</a></div>

<!-- Recall the one-dimensional example with a standard Gaussian and a two-component Gaussian mixture. The left panel shows the ODE of the marginal velocity learned with independent endpoints. Match both ends of the highlighted curve to the line on the right. Reflow changes the coupling. The right panel shows the new conditional training paths. The learned marginal field can still have curved trajectories in general. With a constant velocity along a trajectory, a single Euler step would be exact. Return to diffusion time, with noise at T. We have used a pair of endpoints to define a straight training path. What if we keep the teacher's curved trajectory and ask every point on it to predict the same final image? -->

---
clicks: 0
id: outline-2
section: "Consistency Models"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Distilling the Sampler<br><strong>Consistency Models</strong><br>Distribution Matching</div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 2
id: consistency-function-an-ode-perspective
class: theorems
---

# Consistency function: an ODE perspective

<div class="block">

## Goal

Learn a one-step generator $f_{\btheta}:(\bx_t,t)\mapsto\bx_{\epsilon}$ that pulls any noisy $\bx_t$ on a PF-ODE trajectory back to its data endpoint $\bx_{\epsilon}$, $t\in[\epsilon,T]$.

$\epsilon>0$ is a small cutoff for numerical stability near $t=0$. We treat $\bx_{\epsilon}\approx\bx_0$ as the data sample.

</div>
<div class="block" v-click="1">

## Specification: ODE problem along the trajectory

$$
\underbrace{\frac{d}{dt}\,f_{\btheta}(\bx_t,t)=0}_{\text{constant along the trajectory}},
\qquad
\underbrace{f_{\btheta}(\bx_{\epsilon},\epsilon)=\bx_{\epsilon}}_{\text{endpoint at the cutoff}}
\quad\Longrightarrow\quad
f_{\btheta}(\bx_t,t)=\bx_\epsilon,\quad t\in[\epsilon,T].
$$

</div>
<div class="block" v-click="2">

## The score near zero noise

Suppose all scalar data equal $a$. Adding Gaussian noise with standard deviation $t$ gives

$$
p_t(x)=\cN(a,t^2),\qquad
\frac{d}{dx}\log p_t(x)=-\frac{x-a}{t^2},\qquad t>0.
$$

At $t=0$ the distribution collapses to a point, so its score is undefined. At $t=\epsilon>0$ the score is defined and the Gaussian has standard deviation only $\epsilon$ around $a$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: consistency-function-an-ode-perspective-2
class: theorems
---

# From the consistency ODE to a training loss

$$
\underbrace{\frac{d}{dt}\,f_{\btheta}(\bx_t,t)=0}_{\text{constant along the trajectory}},
\qquad
\underbrace{f_{\btheta}(\bx_{\epsilon},\epsilon)=\bx_{\epsilon}}_{\text{endpoint at the cutoff}}
\quad\Longrightarrow\quad
f_{\btheta}(\bx_t,t)=\bx_\epsilon,\quad t\in[\epsilon,T].
$$

<div class="columns">
<div>

<img src="/figs/pfode-fig1.png" alt="Three noisy points on one probability flow ODE trajectory map to the same data endpoint." style="width:100%;height:auto" />

The red arrows point to $\bx_0$. With the cutoff, the shared endpoint is $\bx_\epsilon$.

</div>
<div v-click="1">

## Training plan

1. **Integrate the ODE** between two times on one trajectory. Their endpoint predictions must agree.
2. **Build in the boundary condition.** At $t=\epsilon$, the network must return its input.
3. **Train on pairs.** One teacher ODE step gives two neighboring points. Use the distance between their endpoint predictions as the loss.

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: self-consistency-the-integrated-form
class: theorems
---

# Self-consistency: the integrated form

Idea is to replace $df_{\btheta}/dt=0$ by a finite difference between two adjacent points.

<div class="block">

## Self-consistency property

$$
f_{\btheta}(\bx_t,t)=f_{\btheta}(\bx_{t'},t'),\quad\forall t,t'\in[\epsilon,T],
$$

whenever $\bx_t$ and $\bx_{t'}$ lie **on the same PF-ODE trajectory.**

</div>
<div v-click="1">

<img src="/figs/cm-fig2.png" alt="Consistency models map points from the same ODE trajectory to the same endpoint" style="width:100%;height:270px;object-fit:contain" />

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 2
id: skip-connection-parameterization
class: theorems
---

# Skip-connection parameterization

To guarantee $f_{\btheta}(\bx_\epsilon,\epsilon)=\bx_\epsilon$, combine the input with the output of a neural network $F_{\btheta}$.

$$
f_{\btheta}(\bx,t)={\color{#007f82}c_{\text{skip}}(t)}\,\bx+{\color{#8854c0}c_{\text{out}}(t)}\,F_{\btheta}(\bx,t).
$$

<div class="block" v-click="1">

## Boundary value at the cutoff

Choose differentiable weights with ${\color{#007f82}c_{\text{skip}}(\epsilon)=1}$ and ${\color{#8854c0}c_{\text{out}}(\epsilon)=0}$. For any network parameters,

$$
f_{\btheta}(\bx_{\epsilon},\epsilon)
={\color{#007f82}1}\cdot\bx_{\epsilon}+{\color{#8854c0}0}\cdot F_{\btheta}(\bx_{\epsilon},\epsilon)
=\bx_{\epsilon}.
$$

</div>
<div class="columns balanced" v-click="2" style="grid-template-columns:1fr 1.2fr">
<div>

## Weights across noise levels

Here $t$ is the noise standard deviation. As $t$ grows, the skip weight falls toward zero and the network output weight rises toward $\sigma_{\text{data}}$.

The plot uses $\epsilon=0.002$ and $\sigma_{\text{data}}=0.5$.

</div>
<div>

<img src="/figs/consistency-coefficients.svg" alt="At the cutoff, the skip weight starts at one and the output weight at zero. As noise increases, the skip weight falls toward zero and the output weight rises toward 0.5." style="display:block;width:100%;height:auto" />

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2206.00364">Karras T. et al. Elucidating the Design Space of Diffusion-Based Generative Models, 2022</a> · <a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

<!-- The cutoff fixes the two values on the left. The curves show one choice adapted from EDM by Song et al. For this plot c_skip(t) = sigma_data² / ((t - epsilon)² + sigma_data²) and c_out(t) = sigma_data (t - epsilon) / sqrt(t² + sigma_data²). At high noise the prediction relies mainly on the network. How does the teacher construct the nearby point for training? -->

---
clicks: 2
id: consistency-teacher-pf-ode
class: theorems
---

# The teacher's probability flow ODE

To estimate $\bx_{t'}$ at an earlier time $t'<t$, the teacher needs the velocity at $\bx_t$.

<div class="block">

## General PF-ODE

$$
\frac{d\bx_t}{dt}={\color{teal}\bff(\bx_t,t)}-\tfrac12{\color{#8854c0}g^2(t)}\,\bs(\bx_t,t),
\qquad \bs(\bx,t)=\nabla_{\bx}\log p_t(\bx).
$$

</div>
<div class="block" v-click="1">

## Special case used in Consistency Models

Song et al. use the **variance-exploding (VE) SDE** with zero drift and choose the noise standard deviation $\sigma(t)=t$. At a fixed $t$, we can sample $\bx_t=\bx_0+t\,\bepsilon$ with $\bepsilon\sim\cN(0,\bI)$.

$$
{\color{teal}\bff(\bx,t)}=0,
\qquad
\underbrace{\int_0^t g^2(u)\,du}_{\text{noise variance per coordinate}}=t^2
\qquad\Longrightarrow\qquad
{\color{#8854c0}g^2(t)}=\frac{d(t^2)}{dt}=2t.
$$

</div>
<div class="block" v-click="2">

## Velocity from the teacher's score

Substitute these coefficients and the frozen score estimate $\bs_{\bphi}(\bx,t)\approx\bs(\bx,t)$ into the general PF-ODE.

$$
\frac{d\bx_t}{dt}
=\underbrace{\color{teal}\bff(\bx_t,t)}_{0}-\tfrac12\underbrace{\color{#8854c0}g^2(t)}_{2t}\,\bs_{\bphi}(\bx_t,t)
=-t\,\bs_{\bphi}(\bx_t,t).
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 2
id: consistency-distillation-cd
class: theorems
---

# Consistency Distillation (CD)

Choose neighboring times $t'<t$ on a grid from $\epsilon$ to $T$. Self-consistency along a PF-ODE trajectory requires

$$
f_{\btheta}(\bx_t,t)=f_{\btheta}(\bx_{t'},t').
$$

<div class="block" v-click="1">

## One Euler step for the VE teacher

Euler uses the teacher's velocity $d\bx_t/dt=-t\,\bs_{\bphi}(\bx_t,t)$ at the starting point.

$$
\hat{\bx}_{t'}=\bx_t+(t'-t)\bigl(-t\,\bs_{\bphi}(\bx_t,t)\bigr)
=\bx_t+\underbrace{t(t-t')}_{>0}\,\bs_{\bphi}(\bx_t,t).
$$

The forward VE-SDE has zero drift, so the step toward lower noise points along the score at $\bx_t$.

</div>
<div class="block" v-click="2">

## CD loss

$$
\cL_{\text{CD}}(\btheta)=\bbE\Bigl[\lambda(t')\,d\bigl(
\underbrace{f_{\btheta}(\bx_t,t)}_{\text{student}},\;
\underbrace{f_{\btheta^-}(\hat{\bx}_{t'},t')}_{\text{target}}
\bigr)\Bigr].
$$

The target weights $\btheta^-$ are an exponential moving average (EMA) of $\btheta$. Only the student receives gradients.

The weight $\lambda(t')>0$ scales the distance $d$ (squared $\ell_2$, $\ell_1$, or LPIPS).

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

<!-- The same loss also works with a Heun step, which averages the velocities at the starting point and the Euler estimate. -->

---
clicks: 1
id: pseudocode-consistency-distillation
class: theorems
---

# Training a consistency model by distillation

Fix a time grid from $\epsilon$ to $T$ and initialize the target network with $\btheta^-=\btheta$.

<div class="block">

## Training

1. Sample an adjacent pair $t'<t$ uniformly from the grid. Draw $\bx_0\sim\pd(\bx)$, $\bepsilon\sim\cN(0,\bI)$.
2. Compute the noisier point $\bx_t=\bx_0+t\,\bepsilon$.
3. Solve one teacher PF-ODE step from $(\bx_t,t)$ to time $t'$ using $\bs_{\bphi}$ to obtain $\hat{\bx}_{t'}$.
4. Compute the loss $\cL=\lambda(t')\,d\bigl(f_{\btheta}(\bx_t,t),\;f_{\btheta^-}(\hat{\bx}_{t'},t')\bigr)$.
5. Update the student $\btheta\leftarrow\btheta-\eta\,\nabla_{\btheta}\cL$ with the target held fixed.
6. Update the EMA target $\btheta^-\leftarrow\mu\,\btheta^-+(1-\mu)\,\btheta$.

</div>
<div class="block" v-click="1">

## Why use the teacher for the second point?

The VE-SDE and its PF-ODE share the same marginal $p_t$, so adding noise to $\bx_0$ gives us $\bx_t\sim p_t$. The teacher estimates the point at $t'$ on the **same PF-ODE trajectory** as $\bx_t$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 3
id: pseudocode-consistency-distillation-2
class: theorems
---

# One-step and multistep consistency sampling

Each call returns an estimate $\hat{\bx}$ of $\bx_\epsilon$. To reach noise level $\tau>\epsilon$, we add a fresh VE noise increment.

$$
\underbrace{\int_\epsilon^\tau g^2(u)\,du}_{\text{added variance per coordinate}}
=\int_\epsilon^\tau 2u\,du=\tau^2-\epsilon^2
\qquad\Longrightarrow\qquad
\bx_\tau=\hat{\bx}+\sqrt{\tau^2-\epsilon^2}\,\bepsilon,\quad \bepsilon\sim\cN(0,\bI).
$$

<div class="block" v-click="1">

## Sampling (Multi-step)

For $M$ network calls, choose $T>\tau_1>\dots>\tau_{M-1}>\epsilon$. Additional calls can improve sample quality.

1. Sample $\bx_T\sim\cN(0,T^2\bI)$ and denoise once to obtain $\hat{\bx}\leftarrow f_{\btheta}(\bx_T,T)$.
2. Sample fresh $\bepsilon\sim\cN(0,\bI)$ for each $i=1,\dots,M{-}1$, set $\bx_{\tau_i}=\hat{\bx}+\sqrt{\tau_i^2-\epsilon^2}\,\bepsilon$, and update $\hat{\bx}\leftarrow f_{\btheta}(\bx_{\tau_i},\tau_i)$.
3. Return $\hat{\bx}$.

</div>
<div class="sampling-strip">
<div v-click="2">
<div>

<img src="/figs/consistency-start.png" alt="Initial Gaussian noise" />

$\bx_T$

</div>
<div class="sampling-arrow">

$f_{\btheta}(\cdot,T)$

</div>
<div>

<img src="/figs/consistency-first.png" alt="First prediction of a handwritten 2 at the cutoff" />

$\hat{\bx}^{(1)}$

</div>
</div>
<div v-click="3">
<div class="sampling-arrow fresh-noise">Fresh noise</div>
<div>

<img src="/figs/consistency-renoised.png" alt="The first prediction with fresh Gaussian noise added" />

$\bx_{\tau_1}$

</div>
<div class="sampling-arrow">

$f_{\btheta}(\cdot,\tau_1)$

</div>
<div>

<img src="/figs/consistency-second.png" alt="Second prediction of the digit at the same cutoff" />

$\hat{\bx}^{(2)}$

</div>
</div>
</div>

<style>
.sampling-strip, .sampling-strip > div {
  display: flex;
  justify-content: center;
  gap: 10px;
  text-align: center;
}
.sampling-strip p { margin: 0; }
.sampling-strip img {
  display: block;
  width: 100px;
  height: 100px;
  margin: 0 auto 4px;
  image-rendering: pixelated;
}
.sampling-arrow {
  position: relative;
  width: 194px;
  height: 52px;
  display: grid;
  place-items: center;
  color: var(--teal);
  border-bottom: 3px solid;
}
.sampling-arrow.fresh-noise { color: #8854c0; border-bottom-style: dashed; }
.sampling-arrow::after {
  content: "";
  position: absolute;
  right: 1px;
  bottom: -8px;
  width: 13px;
  height: 13px;
  border-top: 3px solid;
  border-right: 3px solid;
  transform: rotate(45deg);
}
</style>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a> · Toy example with a Gaussian model of the digit 2.</div>

<!-- Stop at the first prediction for one-step sampling. For two calls, add independent noise and apply the same map at tau_1. The example uses the exact VE PF-ODE of a diagonal Gaussian. Each pixel keeps its standardized value along the trajectory. -->

---
clicks: 2
id: latent-consistency-models-lcm
class: theorems
---

# Latent Consistency Models (LCM)

**Latent diffusion** operates on the codes of a pretrained autoencoder. Stable Diffusion uses this approach.

<div v-click="1">

An LCM learns the **same final code** along each classifier-free guided trajectory of the teacher.

$$
\bz_T \xrightarrow{\quad\text{consistency sampling}\quad} \hat{\bz}_0
\xrightarrow{\quad\text{pretrained decoder}\quad} \hat{\bx}.
$$

</div>
<div v-click="2" style="text-align:center;margin-top:18px">

“A red fox sitting in fresh snow…” &nbsp; Same prompt and seed. Only the number of steps changes.

<div class="lcm-samples">
<div>
<h2>1 step</h2>
<img src="/figs/lcm-fox.jpg" alt="One step produces a soft outline of a red fox in the snow." style="object-position:0% center" />
</div>
<div>
<h2>2 steps</h2>
<img src="/figs/lcm-fox.jpg" alt="Two steps give the fox distinct eyes, ears and fur." style="object-position:25% center" />
</div>
<div>
<h2>4 steps</h2>
<img src="/figs/lcm-fox.jpg" alt="Four steps produce a detailed red fox curled up in the snow." style="object-position:50% center" />
</div>
</div>
</div>

<style>
.lcm-samples { display: flex; justify-content: center; gap: 30px; margin-top: 14px; }
.lcm-samples img { display: block; width: 294px; height: 294px; object-fit: cover; }
</style>

<div class="source"><a href="https://arxiv.org/abs/2112.10752">Rombach R. et al. High-Resolution Image Synthesis with Latent Diffusion Models, 2022</a> · <a href="https://arxiv.org/abs/2310.04378">Luo S. et al. Latent Consistency Models, 2023</a> · <a href="https://arxiv.org/abs/2311.05556">Luo S. et al. LCM-LoRA, 2023</a><br><a href="https://github.com/nipunbatra/generative/blob/main/lectures/lecture4/figures/film/sd/lcm.jpg">Batra, Diffusion models, 2026. Stable Diffusion v1.5 with LCM-LoRA, seed 1.</a></div>

<!-- The original LCM distills the teacher’s guided PF-ODE in latent space. The teacher combines two predictions during training. The student learns to reach the guided endpoint in one or a few calls. LCM-LoRA learns low-rank updates with the base weights fixed. The decoder runs once after the final latent prediction. Each column shows a separate sampling run from the same seed. The time grid and injected noise can change the pose. Use the eyes and fur to discuss what extra calls can recover in this example. The full prompt is “a red fox sitting in fresh snow, soft morning light, wildlife photograph”. The first three frames of the source strip use the same LCM-LoRA adapter and guidance scale 1. -->

---
clicks: 0
id: outline-3
section: "Distribution Matching"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Distilling the Sampler<br>Consistency Models<br><strong>Distribution Matching</strong></div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 4
id: one-step-generator
class: theorems interactive-slide
---

# Matching output distributions with a one-step generator

Recall the two fox poses. For the same prompt and seed, must the student match the teacher’s pose?

<div class="block" v-click="1">

As before, the fox faces left $(-1)$ or right $(+1)$ with equal probability.

$$
\text{Noise from the seed}\quad z\sim\cN(0,1),\qquad
\text{Teacher}\quad x^\star(z)=\operatorname{sign}(z),\qquad
\text{Student}\quad G_\theta(z)\sim p_\theta.
$$

</div>
<div class="columns" v-click="2">
<div>

**Paired MSE** compares images for the same seed.

$$
\bbE_z\bigl[(G_\theta(z)-x^\star(z))^2\bigr]
$$

</div>
<div>

**KL divergence** compares image probabilities.

$$
\text{Forward}\;\KL(\pd\|p_\theta)
\qquad
\text{Reverse}\;\KL(p_\theta\|\pd)
$$

</div>
</div>
<div v-click="3">

<DmdPairing :active="$clicks >= 3" />

</div>
<div class="takeaway" v-click="4">

At a 50/50 split, **both KLs are zero** even if the fox faces the other way for every $z\ne0$.

**Distribution Matching Distillation (DMD)** aims for $\pt\approx\pd$, where $\hat{\bx}=\bG_{\btheta}(\bz)\sim\pt$ and $\bz\sim\cN(0,\bI)$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

<!-- The previous fox pictures were separate LCM runs. Now keep the prompt fixed and imagine just two possible images. Each seed determines a noise draw. Start with flipped signs and follow the two arrows from the same input. Switch to same signs to see which metric changes. Both KLs are zero for either pairing. Select Always +1 to see the two directions disagree when the left-facing fox disappears. For the general one-step generator we suppress the prompt and write the initial VE noise as T times a standard Gaussian vector. DMD chooses reverse KL. We will compare the gradients to see why. -->

---
clicks: 5
id: dmd-noisy-reverse-kl
class: theorems
---

# Reverse KL at a positive noise level

<div class="takeaway">

**DMD minimizes reverse KL** to match the student's output distribution $\pt$ to the data distribution $\pd$.

</div>
<div class="block" v-click="1">

If the supports are **disjoint**, $\pd$ assigns zero probability to the student's support, so $\KL(\pt\|\pd)=+\infty$.

</div>
<div class="block" v-click="2">

## Add Gaussian noise at the same level $t>0$

Draw $\bx_0\sim\pd$, $\bz\sim\cN(0,\bI)$ and fresh noise vectors $\bepsilon',\bepsilon\sim\cN(0,\bI)$ independently.

$$
\bx_t^{\text{real}}=\bx_0+t\,\bepsilon'\sim p_t,
\qquad
\bx_t=\bG_{\btheta}(\bz)+t\,\bepsilon\sim q_{\btheta,t}.
$$

</div>
<div class="block" v-click="3">

## Both noisy distributions have full support

At each $\bx$, we average smooth, strictly positive Gaussian densities centered at the clean samples.

$$
p_t(\bx)=\bbE_{\bx_0\sim\pd}\bigl[\cN(\bx_0,t^2\bI)\bigr]>0,
\qquad
q_{\btheta,t}(\bx)=\bbE_{\bz\sim\cN(0,\bI)}\bigl[\cN(\bG_{\btheta}(\bz),t^2\bI)\bigr]>0.
$$

</div>
<div class="block" v-click="4">

If both clean distributions have finite second moments, the reverse KL at $t>0$ is finite.

$$
D_t(\btheta)=\KL(q_{\btheta,t}\|p_t)
=\bbE_{\bz\sim\cN(0,\bI)}
\bbE_{\bx_t\sim\cN(\bG_{\btheta}(\bz),t^2\bI)}
\bigl[\log q_{\btheta,t}(\bx_t)-\log p_t(\bx_t)\bigr].
$$

</div>
<div class="takeaway" v-click="5">

Can we estimate the **gradient** of $D_t$ from student samples without evaluating either density?

</div>

<div class="source"><a href="https://arxiv.org/abs/1701.07875">Arjovsky M., Chintala S., Bottou L. Wasserstein GAN, 2017</a> · <a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

<!-- The clean reverse KL stays infinite as long as the supports remain disjoint. Convolving with a nondegenerate Gaussian gives smooth positive densities everywhere. Full support alone does not guarantee finite KL. To see why finite second moments suffice, draw the two clean samples independently. By joint convexity, the KL between the mixtures is at most the average KL between the two Gaussian kernels. This upper bound is the expected squared distance between the clean samples divided by 2t². Evaluating either mixture density can still be intractable. Can we differentiate the objective directly? -->

---
clicks: 4
id: kl-gradient-via-score-difference
class: theorems
---

# Differentiating reverse KL through the generator

$$
D_t(\btheta)=\bbE_{\bz\sim\cN(0,\bI)}
\bbE_{\bx_t\sim\cN(\bG_{\btheta}(\bz),t^2\bI)}
\bigl[\log q_{\btheta,t}(\bx_t)-\log p_t(\bx_t)\bigr],
\qquad \bx_t(\btheta)=\bG_{\btheta}(\bz)+t\,\bepsilon,\quad \bepsilon\sim\cN(0,\bI).
$$

Hold $\bz,\bepsilon$ fixed as $\btheta$ varies. Assume $\bG_{\btheta}$ is differentiable and we can differentiate under the integral.

<div class="block" v-click="1">

## Total derivative of the student log density

$$
\nabla_{\btheta}\bigl[\log q_{\btheta,t}(\bx_t(\btheta))\bigr]
=\underbrace{\left.\nabla_{\btheta}\log q_{\btheta,t}(\bx)\right|_{\bx=\bx_t}}_{\text{density changes at fixed }\bx}
+\underbrace{\bJ^\top\nabla_{\bx_t}\log q_{\btheta,t}(\bx_t)}_{\text{input }\bx_t\text{ changes}},
\qquad \bJ=\frac{\partial\bx_t}{\partial\btheta}
=\frac{\partial\bG_{\btheta}(\bz)}{\partial\btheta}.
$$

</div>
<div class="columns">
<div v-click="2">

## The first term averages to zero

$$
\bbE_{\bx\sim q_{\btheta,t}}\bigl[\nabla_{\btheta}\log q_{\btheta,t}(\bx)\bigr]
=\int\nabla_{\btheta}q_{\btheta,t}(\bx)\,d\bx
=\nabla_{\btheta}1=0.
$$

</div>
<div v-click="3">

## $\log p_t(\bx_t)$ depends on $\btheta$ only through $\bx_t$

$$
\nabla_{\bx_t}\log\frac{q_{\btheta,t}(\bx_t)}{p_t(\bx_t)}
=\underbrace{\nabla_{\bx_t}\log q_{\btheta,t}(\bx_t)}_{\bs_{\text{fake}}(\bx_t,t)}
-\underbrace{\nabla_{\bx_t}\log p_t(\bx_t)}_{\bs_{\text{real}}(\bx_t,t)}.
$$

</div>
</div>
<div class="takeaway" v-click="4">

$$
\nabla_{\btheta}D_t(\btheta)
=\bbE_{\bz\sim\cN(0,\bI)}
\bbE_{\bx_t\sim\cN(\bG_{\btheta}(\bz),t^2\bI)}
\Bigl[\bJ^\top\bigl(\bs_{\text{fake}}(\bx_t,t)-\bs_{\text{real}}(\bx_t,t)\bigr)\Bigr].
$$

We can estimate this gradient **without evaluating either density**. For gradient descent, evaluate both scores at the same noisy student output $\bx_t$ and backpropagate $\bs_{\text{real}}-\bs_{\text{fake}}$ through $\bG_{\btheta}$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

<!-- Reparametrization fixes the noise draws. The partial derivative of log q at fixed x vanishes only in expectation. The other term uses the chain rule with J = d x_t / d theta for VE. For x_t = alpha(t) G_theta(z) + sigma(t) epsilon, multiply J by alpha(t). The real score minus the fake score is the spatial gradient of log(p_t / q_theta,t). It vanishes when the two laws match, even where the teacher score is large. -->

---
clicks: 2
id: dmd-disjoint-supports
class: theorems
---

# Gaussian noise makes both scores well defined

$$
\nabla_{\bx_t}\log\frac{q_{\btheta,t}(\bx_t)}{p_t(\bx_t)}
=\underbrace{\nabla_{\bx_t}\log q_{\btheta,t}(\bx_t)}_{\color{red}\bs_{\text{fake}}(\bx_t,t)}
-\underbrace{\nabla_{\bx_t}\log p_t(\bx_t)}_{\color{blue}\bs_{\text{real}}(\bx_t,t)}.
$$

<div class="columns balanced" style="grid-template-columns:1fr 2fr">
<div>
<div class="block" v-click="1">

## (a) Disjoint supports

At the red point we can evaluate the student score. The data density is zero there, so the data score is undefined.

</div>
<div class="block" v-click="2">

## (b) After adding Gaussian noise

Both scores exist at the same noisy student output $\bx_t$.

For **gradient descent**, subtract the red arrow from the blue arrow.

$$
{\color{blue}\bs_{\text{real}}(\bx_t,t)}-{\color{red}\bs_{\text{fake}}(\bx_t,t)}.
$$

</div>
</div>

<img v-click="1" src="/figs/dmd-fig4.svg"
  alt="At the red point only the student score exists before diffusion. After diffusion, a blue arrow points toward the data mode and a red arrow toward the student mode."
  style="width:100%;height:auto"
  :style="{ clipPath: $clicks === 1 ? 'polygon(0 0, 43% 0, 43% 75%, 50% 75%, 50% 100%, 0 100%)' : 'none' }" />

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a> · Illustration by Yin et al. (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</div>

<!-- The arrows represent input gradients. At the red point in panel (a), the data log density is undefined. After smoothing, the blue arrow is the data score and the red arrow is the student score. For the KL gradient we take red minus blue. For descent we reverse the sign and multiply by the transposed generator Jacobian. Both scores are evaluated at a student sample. Could we do the same for forward KL? -->

---
clicks: 3
id: dmd-forward-and-reverse-kl
class: theorems
---

# Choosing the KL direction in DMD

$$
\nabla_{\btheta}D_t(\btheta)
=\bbE_{\bz\sim\cN(0,\bI)}
\bbE_{\bx_t\sim\cN(\bG_{\btheta}(\bz),t^2\bI)}
\Bigl[\bJ^\top\bigl(\bs_{\text{fake}}(\bx_t,t)-\bs_{\text{real}}(\bx_t,t)\bigr)\Bigr].
$$

For **reverse KL**, changing $\btheta$ moves the noisy student output $\bx_t=\bG_{\btheta}(\bz)+t\,\bepsilon$. We can backpropagate the score difference through $\bG_{\btheta}$. Can we do the same for **forward KL**?

<div class="block" v-click="1">

**Forward KL** averages over noisy data. The image $\bx\sim p_t$ stays fixed as $\btheta$ changes.

$$
\begin{aligned}
\KL(p_t\|q_{\btheta,t})
&=\bbE_{\bx\sim p_t}\bigl[\log p_t(\bx)-\log q_{\btheta,t}(\bx)\bigr],\\
\nabla_{\btheta}\KL(p_t\|q_{\btheta,t})
&=-\bbE_{\bx\sim p_t}\bigl[\nabla_{\btheta}\log q_{\btheta,t}(\bx)\bigr].
\end{aligned}
$$

The generator can sample from $q_{\btheta,t}$. It gives us no direct way to evaluate $\log q_{\btheta,t}(\bx)$ for backpropagation.

</div>
<div class="columns" v-click="2">
<div>

## Score matching estimates the input gradient

$$
\bs_{\text{fake}}(\bx,t)=\nabla_{\bx}\log q_{\btheta,t}(\bx)
$$

Vary the **image** $\bx$ and hold the weights fixed.

</div>
<div>

## Forward KL needs the parameter gradient

$$
\nabla_{\btheta}\log q_{\btheta,t}(\bx)
$$

Vary the **weights** $\btheta$ and hold the image fixed.

</div>
</div>
<div class="takeaway" v-click="3">

DMD uses **reverse KL** because we can estimate both input scores at the same student sample $\bx_t$. The teacher estimates $\bs_{\text{real}}$. We can learn $\bs_{\text{fake}}$ from the current generator's samples.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

<!-- Start with the gradient we just derived. For a fixed draw of z and epsilon, changing the generator weights moves the noisy student image. The two input scores tell us how the log density ratio changes along that path. Now switch to a noisy data image. Its value is independent of the student weights, so only the explicit parameter derivative remains. This is the term that averaged to zero under the student distribution. That cancellation need not hold under the data distribution. Even with data, the implicit generator does not give direct access to its log density gradient at a fixed image. The comparison concerns the distribution matching update. The frozen teacher gives us one of the two scores. The other changes with the generator. -->

---
clicks: 2
id: two-score-networks
class: theorems
---

# Two score networks train a one-step generator

We derived the **reverse KL** gradient. To update $\bG_{\btheta}$, we need $\bs_{\text{real}}-\bs_{\text{fake}}$ at the same noisy student image $\bx_t$.

When the student and data distributions match, the scores cancel. **How do we estimate them?**

<div class="block" v-click="1">

## Score of noisy data

$p_t$ stays fixed. The **frozen teacher** $\bs_{\bphi}$ learned this score from real images.

$$
\bs_{\bphi}(\bx_t,t)\approx\bs_{\text{real}}(\bx_t,t)
=\nabla_{\bx_t}\log p_t(\bx_t).
$$

</div>
<div class="block" v-click="2">

## Score of noisy student outputs

$q_{\btheta,t}$ changes as $\bG_{\btheta}$ learns. Train $\bs_{\bpsi}$ on fresh generator samples by **denoising score matching**.

$$
\bs_{\bpsi}(\bx_t,t)\approx\bs_{\text{fake}}(\bx_t,t)
=\nabla_{\bx_t}\log q_{\btheta,t}(\bx_t)
=\bbE\!\left[-\frac{\bepsilon}{t}\,\middle|\,\bx_t,t\right].
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

<!-- Our goal is to match the data distribution in one generator call. We now know how to update the generator if we can estimate two scores. Why would the teacher alone be insufficient? Imagine that the student already matches a Gaussian target. Away from the mean, the data score still points toward the mean. The student score points exactly the same way, so their difference is zero.

Evaluate both networks on the same noisy student image. The teacher supplies the data score estimate without a batch of real images. The second network tracks the changing generator. -->

---
clicks: 3
id: dmd-training-sampling
class: theorems
---

# Training and sampling with DMD

Use the frozen teacher $\bs_{\bphi}$ and the learned score network $\bs_{\bpsi}$ to estimate the gradient of the **matching loss**

$$
\cL_{\text{match}}=\bbE_t[w(t)D_t(\btheta)],\qquad
D_t(\btheta)=\KL(q_{\btheta,t}\|p_t),\qquad w(t)>0\text{ fixed}.
$$

<div class="block" v-click="1">

## Training (distribution matching)

1. Sample $\bz,\bepsilon$ independently from $\cN(0,\bI)$ and $t$ uniformly from a grid of positive noise levels.
2. Compute $\hat{\bx}=\bG_{\btheta}(\bz)$ and $\bx_t=\hat{\bx}+t\,\bepsilon$. Save $\bx_t$ for the score update.
3. Update $\btheta\leftarrow\btheta+\eta\,w(t)\,\bJ^\top\bigl[\bs_{\bphi}(\bx_t,t)-\bs_{\bpsi}(\bx_t,t)\bigr]$. Hold both score values fixed.
4. Update $\bpsi$ with one gradient step on $\|\bs_{\bpsi}(\bx_t,t)+\bepsilon/t\|^2$ using the saved batch. Hold $\btheta$ fixed.

</div>
<div v-click="2">

**Continue training $\bs_{\bpsi}$ from its current weights** on fresh samples from the updated generator $\bG_{\btheta}$.

</div>
<div class="block" v-click="3">

## Sampling

1. Sample $\bz\sim\cN(0,\bI)$.
2. Return $\bG_{\btheta}(\bz)$ in **one network call**.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

<!-- For the descent step, subtract the generator score from the data score and multiply by the transposed generator Jacobian. Hold the score values fixed during this step. For the score update, detach the saved generator outputs.

In DMD, alternate one generator step with one score network step. The saved batch comes from the generator before its update. The next iteration uses fresh samples from the updated generator. Keep the weights of the score network across iterations so it can track the changing distribution. The teacher stays frozen throughout.

In this VE example, average the updates over a batch with a fixed positive weight w(t) for each noise level. The paper also normalizes the generator update per sample. The original DMD algorithm uses an independent regression batch, introduced next. -->

---
clicks: 3
id: dmd1-total-loss
class: theorems
---

# Stabilizing the generator update in DMD

In step 3, we use $\bs_{\bphi}-\bs_{\bpsi}$ at the student's noisy image $\bx_t$. **Is this enough to cover all modes?**

<div class="columns" style="grid-template-columns: 1fr 496px; margin-top: 16px">
<div>
<div class="block" v-click="1">

## Mode dropping

The data (blue) have two modes. Almost all student samples (red dots) cluster around the upper-right mode.

</div>
<div v-click="2">

## A second role for the teacher

For selected seeds, the teacher supplies a **target image**. The gradient of the paired loss is independent of $\bs_{\bpsi}$.

$$
\begin{aligned}
\text{Teacher}\quad &\bz \xrightarrow{\text{many ODE steps}} \bx^\star
    &&\text{store }(\bz,\bx^\star)\\
\text{Student}\quad &\bz \xrightarrow{\text{one network call}} \bG_{\btheta}(\bz)
    &&\text{compare with }\bx^\star
\end{aligned}
$$

</div>
</div>
<div class="columns" style="gap: 16px; text-align: center">
<div v-click="1">

## Matching only

<img src="/figs/dmd-fig3b.png" alt="Matching alone leaves the lower-left data mode almost empty of student samples." style="display:block;width:100%;height:auto" />

</div>
<div v-click="2">

## With regression

<img src="/figs/dmd-fig3c.png" alt="With paired regression, the student samples cluster around both data modes." style="display:block;width:100%;height:auto" />

</div>
</div>
</div>
<div class="block" v-click="3">

## Add paired regression to the loss

Use fresh noise for matching. On stored pairs, measure the perceptual distance with LPIPS.

$$
\cL_{\text{DMD}}(\btheta)
=\underbrace{\bbE_t[w(t)D_t(\btheta)]}_{\cL_{\text{match}}}
+\lambda_{\text{reg}}\,\underbrace{\bbE_{(\bz,\bx^\star)}
\bigl[\operatorname{LPIPS}\bigl(\bG_{\btheta}(\bz),\bx^\star\bigr)\bigr]}_{\cL_{\text{reg}}}.
$$

In this example, the student recovers both modes.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a> · Plots by Yin et al., cropped (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</div>

<!--
Step 3 uses both scores at the student's noisy image. The teacher has not had to generate a target for that seed. In Figure 3, both runs start from the same initialization. With the matching loss alone, the samples spread out near one mode but miss the other. The authors also observed a loss of diversity in images. In Figure 5b, many seeds produced similar gray cars. In the fox example this would correspond to almost every draw facing the same way.

The teacher now has a second role. If it would draw a different car for a given seed, its image gives the student a direct target even when the learned score is inaccurate. The generator update includes the LPIPS gradient. The score update in step 4 and one-step sampling stay the same. Regression helped stabilize training in these experiments.

For this VE example, keep w(t) fixed. The original implementation also normalizes the generator update per sample. Use the same class label for both members of a conditional pair.
-->

---
clicks: 3
id: dmd-training-diagram
class: theorems
---

# Two network updates in DMD

<img src="/figs/dmd-fig2.png" alt="A one-step generator draws an eagle. Two denoisers process the same noisy eagle to estimate the matching gradient. Stored teacher images supply the regression targets." style="display:block;width:100%;height:auto" />

<div class="columns" style="margin-top:8px">
<div v-click="1">

## One-step generator $\bG_{\btheta}$

Matching (red) uses the score difference at $\bx_t$.<br>
Regression (green) pairs images from the same $\bz$.

</div>
<div v-click="2">

## Score network $\bs_{\bpsi}$

The blue path trains $\bs_{\bpsi}$ to denoise student images. The teacher $\bs_{\bphi}$ stays frozen.

</div>
</div>
<div v-click="3">

**Can we stabilize training without costly pairs?**

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a> · Illustration by Yin et al. (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</div>

<!-- Start with the generated eagle. The two images labeled real score and fake score show denoised predictions for the same noisy image. Their difference gives the score difference up to a noise-dependent factor. The matching and regression updates use separate batches.

Return to the green path. Only regression requires stored teacher outputs. For class-conditional CIFAR-10, DMD used 100,000 pairs from an 18-step Heun sampler. What happens if we remove the green path? -->

---
clicks: 4
id: dmd2-improvements
class: theorems
---

# DMD2 stabilizes training without paired regression

With $\lambda_{\text{reg}}=0$, the teacher scores the noisy student image $\bx_t$ without generating a target $\bx^\star$.

$$
\btheta\leftarrow\btheta+\eta\,w(t)\,\bJ^\top\Bigl[
\underbrace{\bs_{\bphi}(\bx_t,t)}_{\text{estimates the score of }p_t}
-
\underbrace{\bs_{\bpsi}(\bx_t,t)}_{\text{must track the score of }q_{\btheta,t}}
\Bigr].
$$

<div class="columns">
<div v-click="1">

## The score network can fall behind

Each generator update can change $q_{\btheta,t}$. If $\bs_{\bpsi}$ still describes the **previous distribution**, the two estimates may fail to cancel even when $q_{\btheta,t}=p_t$.

</div>
<div v-click="2">

## DMD2 lets the score network catch up

Hold $\bG_{\btheta}$ fixed. Update $\bs_{\bpsi}$ **several times**, each time on a fresh batch from $\bG_{\btheta}$. Then use the new score estimate to update $\bG_{\btheta}$ **once**.

</div>
</div>

<table v-click="3">
<thead><tr><th>Paired regression</th><th>Score network updates per generator update</th><th>FID ↓ on ImageNet 64 × 64</th></tr></thead>
<tbody>
<tr><td>Yes (DMD)</td><td>1</td><td>2.62</td></tr>
<tr><td>No</td><td>1</td><td>3.48</td></tr>
<tr><td>No</td><td><strong>5</strong></td><td><strong>2.61</strong></td></tr>
</tbody>
</table>

<div class="takeaway" v-click="4">

**Five score network updates** restored DMD’s FID without pairs. These runs all omit the GAN loss.

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a></div>

<!-- Drop the green regression path. In DMD it supplied a second gradient that was independent of the learned student score. Now the generator relies entirely on the score difference. The frozen teacher scores a noisy student image, so we can skip the teacher's ODE solve for each seed.

Look at the second term in the formula. Suppose the generator has just matched the data distribution. The true scores now cancel. If the learned score still describes the old generator, the next update can push the generator away from that match.

Which network needs more training? Repeat the blue denoising update on fresh images from the same generator so the score network can learn its current distribution. Then use that estimate for one generator update along the red path.

Compare the first two rows. With one score network update per generator update, removing regression raises FID from 2.62 to 3.48. Now compare the last two rows. Increasing the number of score updates to five brings FID back to 2.61. These are the first three rows of Table 3 in DMD2, before adding the GAN loss.

The extra updates only affect training. At sampling time, we only need the generator. We have addressed the error in the learned student score. What if the frozen teacher's score is inaccurate too? -->

---
clicks: 4
id: dmd2-gan-loss
class: theorems
---

# DMD2 learns from real data

Even if $\bs_{\bpsi}$ tracks the student perfectly, the **frozen teacher** $\bs_{\bphi}$ can still misestimate the data score.

<div class="block" v-click="1">

## A discriminator on noisy images

$D$ uses features from $\bs_{\bpsi}$ to distinguish real images $\bx_t^{\text{real}}$ from student outputs $\bx_t$ at noise level $t$.

</div>
<div class="block" v-click="2">

## Generator loss

The generator learns to increase $D(\bx_t,t)$, the estimated probability that its output is real.

$$
\begin{aligned}
\cL_{\text{DMD}}  &= \cL_{\text{match}} + \lambda_{\text{reg}}\,\cL_{\text{reg}},\\
\cL_{\text{DMD2}} &= \cL_{\text{match}} + \lambda_{\text{GAN}}\,\cL_{\text{GAN}},
\qquad \cL_{\text{GAN}} = -\bbE_t\bbE_{\bx_t\sim q_{\btheta,t}}\bigl[\log D(\bx_t,t)\bigr].
\end{aligned}
$$

</div>
<table v-click="3">
<thead><tr><th>One-step student on ImageNet 64 × 64</th><th>Score updates per generator update</th><th>FID ↓</th></tr></thead>
<tbody>
<tr><td>Distribution matching alone</td><td>5</td><td>2.61</td></tr>
<tr><td>Distribution matching + GAN loss</td><td>5</td><td><strong>1.51</strong></td></tr>
</tbody>
</table>

<div class="takeaway" v-click="4">

In **one call**, the student achieved lower FID than the EDM teacher's ODE sampler (2.32 in 511 calls).

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a></div>

<!-- Return to the first score in the generator update. More frequent student score updates leave the teacher's estimate unchanged. The discriminator can learn from independent real images. A real example need not be paired with the seed that produced a student image.

The discriminator head uses features from the bottleneck of the learned student score network. For the generator update, hold the discriminator fixed and backpropagate through its input. In our VE notation the noisy image is G(z) + t times fresh Gaussian noise. The teacher still provides the data score for distribution matching. Only the generator runs at sampling time.

The first row repeats the previous result. Compare rows three and four of Table 3. Neither student uses paired regression. The comparison with the teacher in Table 1 is specific to the ODE sampler. The stochastic teacher reached 1.36. The student reached 1.28 with longer training. What should we feed the student if we give it a second call to refine an image? -->

---
clicks: 3
id: dmd2-backward-simulation
class: theorems
---

# Multistep DMD2 and backward simulation

One call can miss fine details. Starting from $\bx_T\sim\cN(0,\bI)$, let the same student refine its prediction.

$$
\bx_T
\xrightarrow{\;\bG_{\btheta}(\cdot,T)\;}
{\color{#8854c0}\hat{\bx}^{(1)}}
\xrightarrow{\;\text{add fresh noise}\;}
\bx_s^{\text{student}}
\xrightarrow{\;\bG_{\btheta}(\cdot,s)\;}
\hat{\bx}^{(2)},\qquad 0<s<T.
$$

<div class="block" v-click="1">

## A mismatch at the second call

Compare two inputs at the same noise level $s$ using the DDPM schedule and $\bepsilon\sim\cN(0,\bI)$.

$$
\begin{aligned}
\text{Training on real images}\qquad
\bx_s^{\text{real}}&=\sqrt{\bar\alpha_s}\,{\color{teal}\bx_0}+\sqrt{1-\bar\alpha_s}\,\bepsilon,\\[6pt]
\text{Sampling}\qquad
\bx_s^{\text{student}}&=\sqrt{\bar\alpha_s}\,{\color{#8854c0}\hat{\bx}^{(1)}}+\sqrt{1-\bar\alpha_s}\,\bepsilon.
\end{aligned}
$$

Only $\bx_s^{\text{student}}$ carries the errors from the first call.

</div>
<div class="block" v-click="2">

## Backward simulation

During training, **simulate the first call** and add noise to its prediction. Feed $\bx_s^{\text{student}}$ into the second call and apply the distribution matching and GAN losses to $\hat{\bx}^{(2)}$.

</div>
<div class="takeaway" v-click="3">

For the grid $999\to749\to499\to249$, **simulate the first three calls** to train the student at $t=249$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a></div>

<!-- A single call can struggle with fine detail at SDXL resolution. The same time-conditioned generator predicts a clean image at each noise level. In latent diffusion the predictions are latent codes. The two formulas use the same noise draw to isolate the choice of clean input. The DDPM coefficients here play the roles of alpha and sigma in the paper.

The sampling schedule is fixed during training and generation. Choose a call to train and simulate the preceding calls. The four-step example in the paper uses 999, 749, 499 and 249. Draw fresh noise between calls. The noise used to evaluate a generated image in the matching loss is a separate draw. Real images still supply positive examples for the GAN. What changes if we leave out one part of training? -->

---
clicks: 2
id: dmd2-sdxl-ablation
class: theorems
---

# Four-step DMD2 on SDXL

“A teddy bear on a skateboard in Times Square” &nbsp; All four models start from the same noise.

<table style="table-layout:fixed;border-collapse:separate;border-spacing:0">
<colgroup><col style="width:160px" /><col /><col /><col /><col /></colgroup>
<thead><tr><th></th><th>Full DMD2</th><th>No matching loss</th><th>No GAN loss</th><th>No simulation</th></tr></thead>
<tbody>
<tr>
<th>One prompt</th>
<td><img src="/figs/dmd2-bear-full.jpg" alt="The teddy bear stands on a skateboard in Times Square." /></td>
<td><img src="/figs/dmd2-bear-no-matching.jpg" alt="Without distribution matching, the bear floats above the street, away from the wheels." /></td>
<td><img src="/figs/dmd2-bear-no-gan.jpg" alt="Without the GAN loss, a brightly lit teddy bear stands on a board with red wheels." /></td>
<td><img src="/figs/dmd2-bear-no-simulation.jpg" alt="Without backward simulation, the bear sits on a skateboard against a blurred background." /></td>
</tr>
<tr v-click="1"><th>FID ↓</th><td>19.32</td><td>13.77</td><td>26.90</td><td>20.66</td></tr>
<tr v-click="1"><th>CLIP ↑</th><td>0.332</td><td>0.307</td><td>0.328</td><td>0.332</td></tr>
</tbody>
</table>

<div v-click="1">

Scores across **10,000 COCO prompts**. CLIP measures how well images match their prompts.

</div>
<div class="takeaway" v-click="2">

Without distribution matching, FID improves but **prompt alignment** drops. The bear is off the board.

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a> · Images by Yin et al. (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</div>

<!-- Give the audience a moment to find the bear and the skateboard in each image. These are the four samples in the second row of Figure 7 in the arXiv version, with the original prompt and initial noise held fixed. The second model has lost the spatial relation between the two objects.

Table 4 reports aggregate results on 10,000 COCO 2014 prompts. Compare each variant with the full model. Adding the GAN loss reduces FID from 26.90 to 19.32. Backward simulation reduces it from 20.66 to 19.32 with the same reported CLIP score. FID compares distributions of image features and ignores the pairing between a prompt and an image. How close can a few-step student get to its guided teacher on these metrics? -->

---
clicks: 2
id: distillation-sdxl-comparison
class: theorems
---

# Sample quality in one to four network calls

The SDXL teacher uses 50 steps with two CFG predictions per step. Can we match it in **1–4 calls**?

<div v-click="1">

## SDXL models on 10,000 prompts from COCO 2014

<table>
<thead><tr><th>Model</th><th>Evaluations ↓</th><th>FID ↓</th><th>Patch FID ↓</th><th>CLIP ↑</th></tr></thead>
<tbody>
<tr><td>SDXL teacher (CFG = 6)</td><td>100</td><td>19.36</td><td>21.38</td><td>0.332</td></tr>
<tr><td>LCM-SDXL</td><td>4</td><td>22.16</td><td>33.92</td><td>0.317</td></tr>
<tr><td>SDXL-Turbo</td><td>4</td><td>23.19</td><td>23.27</td><td>0.334</td></tr>
<tr><td>SDXL-Lightning</td><td>4</td><td>24.46</td><td>24.56</td><td>0.323</td></tr>
<tr><td>DMD2</td><td><strong>4</strong></td><td><strong>19.32</strong></td><td>20.86</td><td><strong>0.332</strong></td></tr>
<tr><td>DMD2</td><td>1</td><td>19.01</td><td>26.98</td><td>0.336</td></tr>
</tbody>
</table>

</div>
<div class="takeaway" v-click="2">

Four DMD2 calls nearly match the teacher's FID and CLIP score. The one-step model has lower FID but higher **Patch FID**, measured on image crops.

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a><br><a href="https://arxiv.org/abs/2311.17042">Sauer A. et al. Adversarial Diffusion Distillation, 2023</a> · <a href="https://arxiv.org/abs/2402.13929">Lin S. et al. SDXL-Lightning: Progressive Adversarial Diffusion Distillation, 2024</a></div>

<!-- Return to the opening question about quality at one to four evaluations. If asked about the other students in the table, SDXL-Turbo uses real images as positive examples for its discriminator. SDXL-Lightning uses the result of several teacher steps. These are selected rows from Table 2 of DMD2. CFG = 6 is the teacher's reported guidance scale. The table counts denoiser evaluations, so 100 versus 4 is a factor of 25 in evaluations. The two guidance branches can share a batch and runtime includes other work. Patch FID uses 299-pixel center crops to assess local detail. CLIP measures prompt alignment. The one-step and four-step students have separate weights. For one-step SDXL the authors also used 10,000 teacher pairs for initialization. Do not infer that every training stage of every model was free of pairs. We can now generate a whole image without evaluating its density. How did we get here from a table of probabilities for binary images? -->

---
clicks: 0
id: outline-5
section: "Course Overview"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Distilling the Sampler<br>Consistency Models<br>Distribution Matching</div></div></div>
<div class="outline-item current"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 2
id: course-overview-problem-statement
class: theorems
---

# How many probabilities does it take to model a digit?

We observe a finite sample $\bx_1,\ldots,\bx_n$ from an unknown distribution $\pd$. We want to draw **new** digits from a model $\pt$ that captures how real digits vary.

<div class="block" v-click="1">

## A histogram of binary images

| Image size | Possible images | Free probabilities |
|---|---:|---:|
| One pixel | $2$ | $1$ |
| $2\times2$ pixels | $2^4=16$ | $15$ |
| $28\times28$ pixels | $2^{784}$ | $2^{784}-1$ |

A histogram assigns a separate bin to each complete image. Seeing one digit tells it nothing about a slightly different digit.

</div>
<div class="takeaway" v-click="2">

**What can we learn from the examples that we can reuse to generate a whole new sample?**

</div>

---
clicks: 2
id: overview-divergence-minimization
class: theorems
---

# From distribution matching to a training objective

We want $\pt$ to be close to $\pd$. A divergence turns that goal into an optimization problem.

$$
\min_{\btheta} D(\pd\|\pt)
$$

<div class="block" v-click="1">

## Forward KL gives maximum likelihood

$$
\KL(\pd\|\pt)
=\underbrace{\bbE_{\pd}[\log\pd(\bx)]}_{\text{independent of }\btheta}
-\bbE_{\pd}[\log\pt(\bx)].
$$

Replacing the expectation by a sample mean gives an objective we can compute on the training set.

$$
\max_{\btheta}\;\frac{1}{n}\sum_{i=1}^{n}\log\pt(\bx_i).
$$

</div>
<div class="takeaway" v-click="2">

To use this objective directly, we need to compute the probability or density of an observed sample. How can we do that for a whole sequence?

</div>

---
clicks: 2
id: overview-autoregression
class: theorems
---

# Autoregression generates one token at a time

The chain rule gives the exact probability of a sequence in a fixed order.

$$
\pt(\bx)=\prod_{j=1}^{m}\pt(x_j\mid\bx_{1:j-1}).
$$

<div class="block" v-click="1">

## What does one sentence teach the model?

<div class="token-sequence" style="grid-template-columns:repeat(6,1fr)"><span>We</span><span>flew</span><span>to</span><span>New</span><span>York</span><span>City</span></div>

After “We flew to”, the observed target is **New**. After “We flew to New”, it is **York**. The same network learns from every prefix in the data.

</div>
<div class="takeaway" v-click="2">

At generation time, sample the next token and append it to the prefix. Each draw supplies the context for the next one.

</div>

---
clicks: 1
id: overview-normalizing-flows
class: theorems
---

# Normalizing flows learn an invertible change of coordinates

An invertible map $\bz=\bff_{\btheta}(\bx)$ sends data to a simple base distribution. The change in volume tells us how to convert densities.

$$
\log\pt(\bx)=\log p(\bz)+\log\left|\det\frac{\partial\bff_{\btheta}(\bx)}{\partial\bx}\right|.
$$

<div v-click="1">

<img class="figure-bottom" src="/figs/flows_how2.png" alt="Two interlocking half-moons map to a Gaussian cloud. Applying the inverse to new Gaussian samples recreates the two arcs." />

Fit the map by maximum likelihood. To generate a point on one of the arcs, draw $\bz\sim p(\bz)$ and apply **the same map in reverse**, $\bx=\bff_{\btheta}^{-1}(\bz)$.

</div>

<div class="source"><a href="https://arxiv.org/abs/1605.08803">Dinh L., Sohl-Dickstein J., Bengio S. Density Estimation Using Real NVP, 2016</a></div>

---
clicks: 2
id: overview-variational-autoencoders
class: theorems
---

# A VAE learns latent explanations for an observation

Draw a latent code $\bz\sim p(\bz)$, then draw $\bx\sim\pt(\bx\mid\bz)$ from a decoder. Many codes can explain the same $\bx$. Its likelihood adds up their contributions.

$$
\pt(\bx)=\int p(\bz)\,\pt(\bx\mid\bz)\,d\bz.
$$

<div class="block" v-click="1">

## The encoder makes a lower bound trainable

The encoder $q_{\bphi}(\bz\mid\bx)$ proposes codes for the observed example. The encoder and decoder maximize the **ELBO** together.

$$
\log\pt(\bx)\;\ge\;
\underbrace{\bbE_{q_{\bphi}(\bz\mid\bx)}[\log\pt(\bx\mid\bz)]}_{\text{reconstruction}}
-\underbrace{\KL\bigl(q_{\bphi}(\bz\mid\bx)\|p(\bz)\bigr)}_{\text{regularization toward the prior}}.
$$

Reparametrizing an encoder draw lets the reconstruction gradient reach the encoder.

</div>
<div class="takeaway" v-click="2">

To generate a new example, start at the prior and use the decoder. The encoder was needed to learn from observed examples.

</div>

<div class="source"><a href="https://arxiv.org/abs/1312.6114">Kingma D. P., Welling M. Auto-Encoding Variational Bayes, 2013</a></div>

---
clicks: 2
id: overview-vector-quantization
class: theorems
---

# VQ-VAE turns an image into a sequence modeling problem

A tokenizer represents each location in the encoder output by its nearest codebook entry. The decoder learns to reconstruct an image from the resulting grid of codes.

<img class="figure-top" src="/figs/vqvae.png" alt="An encoder maps image regions to vectors, the quantizer looks up their nearest codebook entries, and a decoder reconstructs the image." />

<div class="block" v-click="1">

## Which code grids should we sample?

Freeze the tokenizer. Its code grids give samples from the **aggregated posterior**. Fit an autoregressive prior to those grids in a fixed order.

$$
p_{\bpsi}(\bc)=\prod_{j=1}^{M}p_{\bpsi}(c_j\mid c_1,\ldots,c_{j-1}).
$$

</div>
<div class="takeaway" v-click="2">

For a new image, sample a grid from the prior, look up its code vectors, and decode it. The next-token model now predicts **image codes**.

</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

---
clicks: 2
id: overview-adversarial-models
class: theorems
---

# GANs learn by comparing real and generated samples

A generator turns a noise draw into a sample, $\bx=\bG_{\btheta}(\bz)$, $\bz\sim p(\bz)$. How can we fit it when we can draw from $\pt$ but cannot evaluate $\pt(\bx)$?

<div class="block" v-click="1">

## Learn a test from the two sets of samples

| Model | What distinguishes the samples? | What does the generator try to reduce? |
|---|---|---|
| GAN | A discriminator predicts real or generated. | With the optimal discriminator, the minimax objective is $2\JSD(\pd\|\pt)-2\log 2$. |
| WGAN | A 1-Lipschitz critic assigns a score to each sample. | The largest gap between mean scores over all such critics is the Wasserstein-1 distance. |

</div>
<div class="takeaway" v-click="2">

A generator that draws only convincing sevens may achieve high **precision** and low **recall**. Evaluating a generator requires checking which parts of the data it covers.

</div>

<div class="source"><a href="https://arxiv.org/abs/1406.2661">Goodfellow I. J. et al. Generative Adversarial Networks, 2014</a> · <a href="https://arxiv.org/abs/1701.07875">Arjovsky M., Chintala S., Bottou L. Wasserstein GAN, 2017</a><br><a href="https://arxiv.org/abs/1904.06991">Kynkäänniemi T. et al. Improved Precision and Recall Metric for Assessing Generative Models, 2019</a></div>

---
clicks: 2
id: overview-score-matching
class: theorems
---

# Denoising score matching learns the score from noisy samples

Langevin dynamics needs the **score** $\nabla_{\bx}\log\pd(\bx)$. We have samples, but we do not know their density. Add Gaussian noise with $\sigma>0$.

$$
\bx_\sigma=\bx+\sigma\bepsilon,\qquad
\bx\sim\pd,\quad\bepsilon\sim\cN(0,\bI).
$$

<div class="block" v-click="1">

## The noise we added gives us a target

Given only $\bx_\sigma$, the best squared-error prediction of the conditional score is the noisy-data score.

$$
\underbrace{\nabla_{\bx_\sigma}\log q(\bx_\sigma\mid\bx)}_{\text{known during training}}
={\color{teal}-\frac{\bepsilon}{\sigma}}
\qquad\Longrightarrow\qquad
\bbE\!\left[{\color{teal}-\frac{\bepsilon}{\sigma}}\,\middle|\,\bx_\sigma\right]
=\nabla_{\bx_\sigma}\log q(\bx_\sigma).
$$

</div>
<div v-click="2">

<img class="figure-top" style="height:145px" src="/figs/multi_scale.jpg" alt="Two clusters become increasingly blurred as Gaussian noise increases from left to right." />

High noise helps us move between modes. Low noise reveals detail. **Can we use both to sample?**

</div>

<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a> · <a href="https://arxiv.org/abs/1907.05600">Song Y., Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019</a><br>Image credit: <a href="https://yang-song.net/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

<!-- For continuous data, the score points in the direction of steepest increase of log density. In the gap between well-separated modes, we see few training examples. Smoothing gives us examples there. Read the picture from right to left to plan a sampler. -->

---
clicks: 2
id: overview-ncsn
class: theorems
---

# Noise-Conditioned Score Network (NCSN)

At noise levels $0<\sigma_1<\cdots<\sigma_T$, train one network to estimate the score of each noisy density.

$$
\bx_t=\bx_0+\sigma_t\bepsilon,\qquad
\bx_0\sim\pd,\quad \bepsilon\sim\cN(0,\bI).
$$

<div class="block" v-click="1">

## The network sees both the noisy sample and its noise level

Weight each squared error by $\sigma_t^2$ to compensate for the scale of the target.

$$
\sigma_t^2\left\|\bs_{\btheta,\sigma_t}(\bx_t)+\frac{\bepsilon}{\sigma_t}\right\|^2
=\Bigl\|\underbrace{-\sigma_t\bs_{\btheta,\sigma_t}(\bx_t)}_{\text{predicted noise}}-\bepsilon\Bigr\|^2.
$$

</div>
<div class="block" v-click="2">

## Annealed Langevin dynamics

Start from $\bx_T^0\sim\cN(0,\sigma_T^2\bI)$. At **fixed** $\sigma_t$, take $L$ steps with fresh Gaussian noise.

$$
\bx_t^l=\bx_t^{l-1}+\frac{\eta_t}{2}\,\bs_{\btheta,\sigma_t}(\bx_t^{l-1})
+\sqrt{\eta_t}\,\bepsilon_t^l,\qquad l=1,\ldots,L.
$$

For $t>1$, lower the noise level and reuse the last sample, $\bx_{t-1}^0=\bx_t^L$.

</div>

<div class="source"><a href="https://arxiv.org/abs/1907.05600">Song Y., Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019</a><br><a href="https://arxiv.org/abs/2006.09011">Song Y., Ermon S. Improved Techniques for Training Score-Based Generative Models, 2020</a></div>

<!-- Choose the largest level so that the Gaussian is a good approximation to the noisy data, and the smallest level so that little noise remains. The inner loop only approximately samples a fixed distribution. Could we learn the transition to the next level directly? -->

---
clicks: 2
id: diffusion-models-l7-l8
class: theorems
---

# DDPM learns to reverse a Gaussian Markov chain

A **Denoising Diffusion Probabilistic Model (DDPM)** treats the noisy states as the latents of a hierarchical VAE. Its fixed encoder adds a little Gaussian noise at each step.

$$
\bx_0 \xrightarrow{\,q\,} \bx_1 \xrightarrow{\,q\,} \cdots \xrightarrow{\,q\,} \bx_T,
\qquad
\bx_t=\sqrt{1-\beta_t}\,\bx_{t-1}+\sqrt{\beta_t}\,\bepsilon_t,
\quad \bepsilon_t\sim\cN(0,\bI).
$$

<div class="block" v-click="1">

## One draw reaches any noise level

With $\alpha_t=1-\beta_t$ and $\bar\alpha_t=\prod_{s=1}^t\alpha_s$, the accumulated noise is Gaussian.

$$
\bx_t=\sqrt{\bar\alpha_t}\,\bx_0+\sqrt{1-\bar\alpha_t}\,\bepsilon,
\qquad\bepsilon\sim\cN(0,\bI).
$$

</div>
<div class="block" v-click="2">

## The ELBO gives a target for each reverse transition

$$
\bx_0 \xleftarrow{\,\pt\,} \bx_1 \xleftarrow{\,\pt\,} \cdots \xleftarrow{\,\pt\,} \bx_T,
\qquad
\KL\Bigl(
\underbrace{q(\bx_{t-1}\mid\bx_t,\bx_0)}_{\text{known during training}}
\Big\|
\underbrace{\pt(\bx_{t-1}\mid\bx_t)}_{\text{learned reverse step}}
\Bigr),\quad t\ge 2.
$$

For Gaussians with fixed reverse variance, minimizing this KL amounts to fitting the **reverse mean**.

</div>

<div class="source"><a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020</a></div>

<!-- The independent step noises combine into one standard Gaussian after rescaling. With small enough alpha bar at T the terminal distribution is close to the standard Gaussian. The displayed KL is inside the expectation for each intermediate ELBO term. The final step to the data is the reconstruction term. -->

---
clicks: 2
id: overview-ddpm-noise-prediction
class: theorems
---

# DDPM predicts the noise to set the reverse mean

Draw $t\sim\Uniform\{1,\ldots,T\}$ and $\bx_t=\sqrt{\bar\alpha_t}\,\bx_0+\sqrt{1-\bar\alpha_t}\,\bepsilon$. We can express the posterior mean in terms of the noise we added.

$$
\tilde{\bmu}_t(\bx_t,\bx_0)=\frac{1}{\sqrt{\alpha_t}}
\left(\bx_t-\frac{\beta_t}{\sqrt{1-\bar\alpha_t}}\,{\color{teal}\bepsilon}\right).
$$

<div class="block" v-click="1">

## Replace the unknown noise with a prediction

$$
\bmu_{\btheta,t}(\bx_t)=\frac{1}{\sqrt{\alpha_t}}
\left(\bx_t-\frac{\beta_t}{\sqrt{1-\bar\alpha_t}}\,{\color{#8854c0}\bepsilon_{\btheta,t}(\bx_t)}\right).
$$

Dropping the time-dependent ELBO weights gives the **DDPM simple loss**.

$$
\cL_{\text{simple}}=\left\|{\color{teal}\bepsilon}-{\color{#8854c0}\bepsilon_{\btheta,t}(\bx_t)}\right\|^2.
$$

</div>
<div class="takeaway" v-click="2">

From $\bx_T\sim\cN(0,\bI)$, each draw moves to the **next lower noise level**. At $t=1$, return the decoder mean.

$$
\bx_{t-1}=\bmu_{\btheta,t}(\bx_t)+\sqrt{\tilde\beta_t}\,\bepsilon_t,
\qquad\bepsilon_t\sim\cN(0,\bI),\quad t=T,\ldots,2.
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020</a></div>

<!-- The reverse variance is fixed to the forward posterior variance. Subtract the two means to see that only the noise prediction error remains, up to a known factor. The target uses the accumulated noise. The reverse transition draws fresh noise. Contrast this step with repeated Langevin updates at a fixed level. -->

---
clicks: 2
id: overview-denoiser-sampling
class: theorems
---

# DDIM and guidance reuse the DDPM denoiser

The DDPM network predicts $\bepsilon_{\btheta,t}(\bx_t)$. We can choose how far to step and, for a conditional model, how strongly to use a prompt.

<div class="block" v-click="1">

## DDIM changes the step

From $\bx_t$, use the DDPM network to estimate the clean sample $\hat{\bx}_0$ and noise $\hat{\bepsilon}$. Deterministic DDIM recombines these estimates at a chosen lower noise level $s<t$.

$$
\bx_s=\sqrt{\bar\alpha_s}\,\hat{\bx}_0+\sqrt{1-\bar\alpha_s}\,\hat{\bepsilon}.
$$

A shorter grid of noise levels needs fewer denoiser calls.

</div>
<div class="block" v-click="2">

## Classifier-free guidance changes the prediction

For a denoiser trained with condition dropout, $\gamma$ controls how we combine predictions with and without the prompt $\by$.

$$
\hat{\bepsilon}_{\btheta}
=\bepsilon_{\btheta}(\bx_t,t,\varnothing)
+\gamma\bigl[\bepsilon_{\btheta}(\bx_t,t,\by)-\bepsilon_{\btheta}(\bx_t,t,\varnothing)\bigr].
$$

At $\gamma=1$ we recover the conditional prediction. At $\gamma>1$ we amplify the change due to the prompt.

</div>

<div class="source"><a href="https://arxiv.org/abs/2010.02502">Song J., Meng C., Ermon S. Denoising Diffusion Implicit Models, 2020</a> · <a href="https://arxiv.org/abs/2207.12598">Ho J., Salimans T. Classifier-Free Diffusion Guidance, 2022</a></div>

<!-- DDIM lets us choose the grid of noise levels. What would it mean to define the motion continuously and choose the grid only when we sample? Start with a familiar deterministic map, a normalizing flow. -->

---
clicks: 2
id: overview-continuous-normalizing-flows
class: theorems
---

# From discrete layers to a continuous normalizing flow

Split $[0,1]$ into $K$ steps of length $h=1/K$. Each residual layer moves its input by a small amount.

$$
\bx(t+h)=\bx(t)+h\,\bv_{\btheta}(\bx(t),t).
$$

<div class="block" v-click="1">

## As the number of layers grows, the step size tends to zero

$$
\frac{\bx(t+h)-\bx(t)}{h}=\bv_{\btheta}(\bx(t),t)
\quad\xrightarrow{\ h\to0\ }\quad
\frac{d\bx(t)}{dt}=\bv_{\btheta}(\bx(t),t).
$$

<div class="columns balanced">
<div>

For a smooth, Lipschitz velocity field, the ODE has a unique solution. Integrate forward to generate a sample and backward to recover its noise.

</div>
<img class="figure-bottom" style="height:195px" src="/figs/cnf_flow.png" alt="Continuous trajectories carry samples from a simple density to one with three peaks." />
</div>
</div>
<div class="takeaway" v-click="2">

For $p_t>0$, the layerwise log determinants become a **rate of change** along the trajectory.

$$
\frac{d}{dt}\log p_t(\bx(t))=-\diver\bv_{\btheta}(\bx(t),t).
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/1806.07366">Chen R. T. Q. et al. Neural Ordinary Differential Equations, 2018</a> · <a href="https://arxiv.org/abs/1810.01367">Grathwohl W. et al. FFJORD: Free-form Continuous Dynamics for Scalable Reversible Generative Models, 2018</a></div>

<!-- Assume the velocity is continuous in time with a bounded continuous spatial derivative, and the density is positive on the trajectory. For a spatial Lipschitz bound L, hL below one suffices for invertible residual steps. The number of layers grows as h decreases. The limiting field defines the model, while a numerical solver chooses the grid. -->

---
clicks: 2
id: overview-forward-diffusion-sdes
class: theorems
---

# Gaussian diffusion in continuous time

Adding Brownian noise to the ODE gives a **stochastic differential equation** with drift $\bff$ and diffusion coefficient $g$.

$$
d\bx={\color{teal}\bff(\bx,t)}\,dt+{\color{#8854c0}g(t)}\,d\bw.
$$

<div class="columns" v-click="1">
<div>

## Variance exploding (VE)

To match the **NCSN** perturbations, keep the signal and increase the noise variance from $\sigma^2(0)=0$.

$$
d\bx={\color{#8854c0}\sqrt{\frac{d\sigma^2(t)}{dt}}}\,d\bw.
$$

</div>
<div>

## Variance preserving (VP)

In the **DDPM** forward chain, set $\beta_k=\beta(t_k)\,\Delta t$ and let $\Delta t\to0$. The signal shrinks as noise enters.

$$
d\bx={\color{teal}-\tfrac12\beta(t)\bx}\,dt+{\color{#8854c0}\sqrt{\beta(t)}}\,d\bw.
$$

</div>
</div>
<div class="takeaway" v-click="2">

Both processes start at $p_0=\pd$. We choose the noise schedule so that $p_T$ is close to a simple Gaussian. **What else do we need to run the process backward?**

</div>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a></div>

<!-- Assume an increasing noise schedule and enough total noise for the chosen prior to approximate the terminal law. For VP, the forward coefficient sqrt(1 - beta times dt) gives the drift to first order. The noise increment scales as the square root of dt. VE matches the one-time NCSN perturbations, without specifying the annealed Langevin sampler. -->

---
clicks: 2
id: continuous-dynamics-sde-l9-l10
class: theorems
---

# One score gives us two samplers

For $d\bx=\bff(\bx,t)\,dt+g(t)\,d\bw$, start at $\bx_T\sim p_T$ and run from $T$ to $0$ with $dt<0$.

$$
{\color{teal}\bs(\bx,t)}=\nabla_{\bx}\log p_t(\bx).
$$

<div class="columns" v-click="1">
<div>

## Reverse SDE

$$
d\bx=[\bff-g^2{\color{teal}\bs}]\,dt+g\,d\bar{\bw}
$$

Fresh noise at each step.

</div>
<div>

## Probability flow ODE

$$
d\bx=\bigl[\bff-\tfrac12 g^2{\color{teal}\bs}\bigr]\,dt
$$

One trajectory per initial point.

</div>
</div>
<div v-click="2">

<img class="figure-top" style="height:235px" src="/figs/probability_flow.png" alt="Smooth white ODE paths and jagged colored SDE paths over the same time-dependent density." />

With the exact score, both processes have **the same marginal density** $p_t$ at every time. The probability flow ODE turns a score model into a continuous normalizing flow.

</div>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a></div>

<!-- In the figure, noise is on the right. Follow one white curve and one colored path to the left. The two processes agree in distribution at each time, even though their trajectories differ. The reverse SDE uses a reverse-time Wiener process. -->

---
clicks: 2
id: overview-three-views-of-diffusion
class: theorems
---

# Three views of diffusion lead to one denoising problem

| Starting point | What do we need to generate a sample? |
|---|---|
| **Score matching** (NCSN) | The score at each noise level for Langevin dynamics. |
| **Gaussian diffusion** (DDPM) | A noise prediction to set the mean of each reverse step. |
| **Continuous diffusion** (SDE) | The score to correct the drift when we reverse time. |

<div class="block" v-click="1">

## At each noise level, the optimal noise prediction gives us the score

<div class="columns">
<div>

$$
\begin{aligned}
\text{NCSN}\qquad \bx_t&=\bx_0+\sigma_t\bepsilon,\\
\nabla_{\bx_t}\log q(\bx_t)&=-\frac{{\color{teal}\bbE[\bepsilon\mid\bx_t]}}{\sigma_t}.
\end{aligned}
$$

</div>
<div>

$$
\begin{aligned}
\text{DDPM}\qquad \bx_t&=\sqrt{\bar\alpha_t}\bx_0+\sqrt{1-\bar\alpha_t}\bepsilon,\\
\nabla_{\bx_t}\log q(\bx_t)&=-\frac{{\color{teal}\bbE[\bepsilon\mid\bx_t]}}{\sqrt{1-\bar\alpha_t}}.
\end{aligned}
$$

</div>
</div>

</div>
<div class="takeaway" v-click="2">

All three approaches can learn from **the noise we added**. They differ in how they use the prediction to move from noise to data.

</div>

<div class="source"><a href="https://arxiv.org/abs/1907.05600">Song Y., Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019</a> · <a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020</a><br><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a></div>

<!-- In each column q is the noisy marginal for the perturbation above it. At positive noise levels, variance-weighted denoising score matching becomes noise-prediction MSE. The continuous-time versions use the corresponding VE or VP marginal score. The probability flow ODE expresses a velocity through this score. Could we train the velocity directly? -->

---
clicks: 3
id: flow-matching-l10-l11
class: theorems
---

# Flow matching can learn the probability flow velocity directly

In the VE diffusion used for consistency models, the noise scale equals diffusion time. Flow matching time $t$ corresponds to diffusion time $1-t$. Reversing time changes the sign of the velocity.

$$
\underbrace{-(1-t)\,\bs(\bx,1-t)}_{\text{forward probability flow}}
\quad\xrightarrow{\text{reverse time}}\quad
\underbrace{{\color{teal}(1-t)\,\bs(\bx,1-t)}}_{\text{velocity toward data}}.
$$

<div class="block" v-click="1">

## A training path with the same noise levels

Hold $\bx_1\sim\pd$ and $\bepsilon\sim\cN(0,\bI)$ fixed along the path. For $0\le t<1$,

$$
\bx_t=\bx_1+(1-t)\bepsilon
\qquad\Longrightarrow\qquad
\frac{d\bx_t}{dt}={\color{teal}-\bepsilon}.
$$

</div>
<div class="block" v-click="2">

## Conditional flow matching

Fit $\bv_{\btheta}(\bx_t,t)$ to $-\bepsilon$. The squared-error optimum averages velocities at the current point.

$$
\bv^*(\bx,t)=\bbE[{\color{teal}-\bepsilon}\mid\bx_t=\bx]
=(1-t)\,\bbE\!\left[-\frac{\bepsilon}{1-t}\,\middle|\,\bx_t=\bx\right]
={\color{teal}(1-t)\,\bs(\bx,1-t)}.
$$

</div>
<div class="takeaway" v-click="3">

We recover the **probability flow velocity**. Our path starts at $\bx_1+\bepsilon$. Can we start at pure noise?

</div>

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022</a> · <a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

<!-- Recall the forward VE probability flow velocity, minus the noise level times the score. As generation time increases from zero to one, diffusion time decreases from one to zero. Holding epsilon fixed reproduces the conditional marginals without simulating an SDE trajectory. Next choose a path that starts at a standard Gaussian exactly. -->

---
clicks: 2
id: overview-rectified-flow
class: theorems
---

<script setup>
import FlowPathsDemo from '../lecture11/components/FlowPathsDemo.vue'
</script>

# Rectified flow starts at pure noise

Pair independent draws $\bx_0\sim\cN(0,\bI)$ and $\bx_1\sim\pd$. Let the signal grow as the noise fades.

$$
\bx_t=(1-t)\bx_0+t\bx_1
\qquad\Longrightarrow\qquad
\frac{d\bx_t}{dt}={\color{teal}\bx_1-\bx_0}.
$$

<div class="block" v-click="1">

At $t\sim\Uniform[0,1]$, one pair gives a velocity target **without solving an ODE**.

$$
\cL=\big\|\bv_{\btheta}(\bx_t,t)-({\color{teal}\bx_1-\bx_0})\big\|^2,
\qquad
\bv^*(\bx,t)=\bbE[\bx_1-\bx_0\mid\bx_t=\bx].
$$

</div>
<div v-click="2">

From fresh noise, solve $d\bx(t)/dt=\bv_{\btheta}(\bx(t),t)$ to $t=1$. The averaged field can produce **curved trajectories** even when every training path is straight.

<FlowPathsDemo compare static-view />

</div>

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022</a> · <a href="https://arxiv.org/abs/2209.03003">Liu X., Gong C., Liu Q. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow, 2022</a></div>

<!-- In both panels the horizontal axis is time. On the left each pair specifies its own displacement. On the right each location has a single velocity. Point to the same starting particles and compare which mode they reach. All these paths used real-valued states. How would we corrupt and then restore discrete tokens? -->

---
clicks: 2
id: discrete-diffusion-l12-l13
class: theorems
---

# Discrete diffusion replaces Gaussian noise with token transitions

Adding a real-valued noise vector to a token would take us outside the vocabulary. We can still build a Markov chain that gradually removes information.

<div class="columns" v-click="1">
<div>

## Gaussian diffusion

A step shrinks the signal and adds noise.

$$
q(\bx_t\mid\bx_{t-1})=\cN(\sqrt{1-\beta_t}\,\bx_{t-1},\beta_t\bI).
$$

</div>
<div>

## Discrete diffusion

A step draws a new one-hot token.

$$
q(\bx_t\mid\bx_{t-1})=\Cat(\bQ_t\bx_{t-1}).
$$

</div>
</div>
<div class="block" v-click="2">

## The transition matrix determines the noise distribution

Column $j$ of $\bQ_t$ gives the probabilities of the next token given token $j$. Repeated steps give

$$
q(\bx_t\mid\bx_0)=\Cat\bigl(\underbrace{\bQ_t\cdots\bQ_1}_{\bQ_{1:t}}\bx_0\bigr).
$$

| Corruption with probability $\beta_t$ | Limiting distribution as the original signal vanishes |
|---|---|
| Replace the token by a uniform draw. | All $K$ tokens have probability $1/K$. |
| Replace the token by an absorbing mask. | All probability is on the mask. |

</div>

<div class="source"><a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020</a> · <a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a></div>

<!-- Both constructions can sample a training state directly at time t. A uniform redraw can reproduce the original token. Once masked, an absorbing state stays masked. Start the reverse chain from the corresponding terminal prior. -->

---
clicks: 2
id: overview-discrete-reverse-process
class: theorems
---

# A discrete denoiser learns dependencies across positions

Let $\bX_t=[\bx_t^1,\ldots,\bx_t^m]$ be a sequence. Each forward step corrupts the tokens independently given the previous sequence.

$$
q(\bX_t\mid\bX_{t-1})=\prod_{i=1}^m q(\bx_t^i\mid{\color{teal}\bx_{t-1}^i}).
$$

<div class="block" v-click="1">

## Each reverse prediction sees the whole noisy sequence

$$
\pt(\bX_{t-1}\mid\bX_t)=\prod_{i=1}^m\pt(\bx_{t-1}^i\mid{\color{#8854c0}\bX_t}).
$$

The model predicts all positions in parallel. Each prediction can use context from every other position.

</div>
<div class="block" v-click="2">

## The ELBO now gives a categorical loss

$$
\sum_{i=1}^m\KL\Bigl(
\underbrace{q(\bx_{t-1}^i\mid\bx_t^i,\bx_0^i)}_{\text{known during training}}
\Big\|
\underbrace{\pt(\bx_{t-1}^i\mid{\color{#8854c0}\bX_t})}_{\text{learned reverse step}}
\Bigr),\qquad t\ge 2.
$$

Each term is a **cross-entropy** up to a constant. To generate, draw $\bX_T$ from the noise prior and sample backward. Each new sequence supplies the context for the next step.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a></div>

<!-- Compare the underbraces to DDPM. In both models the training example makes the posterior tractable. The conditional independence on the reverse side is a modeling choice. At t = 1 the target is the observed token. -->

---
clicks: 2
id: overview-block-diffusion-synthesis
class: theorems
---

# Block diffusion connects denoising with autoregression

If the reverse model copies visible tokens and matches the unmasking probability, the absorbing diffusion loss reduces to **weighted cross-entropy on masked positions**. How many tokens should we denoise together?

<img src="/figs/block-factorization.svg" alt="We flew to New York City, grouped into six one-token factors, two three-token factors, or one six-token factor." style="display:block;width:100%;max-width:1060px;margin:12px auto" />

<div v-click="1">

$$
\pt(\bX_0)=\prod_{b=1}^{B}
\underbrace{\pt\bigl(\bX_0^{I_b}\mid\bX_0^{<b}\bigr)}_{\text{masked diffusion in block }b}.
$$

</div>
<div class="takeaway" v-click="2">

In the middle row, the prefix “We flew to” stays fixed. If the model reveals “York” first, both “New” and “City” can use it as context on the next pass.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a> · <a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025</a></div>

<!-- At block size one, generation is autoregressive. A single block spans the full sequence at the opposite extreme. Within a masked block the denoiser predicts clean tokens and copies visible ones. Each mask is revealed with the prescribed unmasking probability. -->

---
clicks: 0
id: summary
class: summary
---

# Summary

- **Guidance distillation** combines two CFG calls into one. **Progressive distillation** halves the steps.
- **Direct distillation** pairs noise with a teacher sample. **Reflow** learns velocities from these pairs.
- **Consistency models** predict the same endpoint $\bx_\epsilon$ along a PF-ODE trajectory. CD pairs inputs using one teacher step. **LCM** predicts the guided endpoint in latent space.
- **DMD** uses the difference between teacher and student scores. **DMD2** drops paired regression, updates the student score more often and adds a GAN loss on real images. **Backward simulation** trains later calls on noisy predictions from earlier calls.
- **Score matching, DDPM and reverse SDEs** all use the noisy-data score. On a diffusion path, flow matching can learn the probability flow velocity directly.
- **Parameter sharing** lets a model generalize to unseen examples. We can reuse a predictor at each step or learn a map from noise to a whole sample.
