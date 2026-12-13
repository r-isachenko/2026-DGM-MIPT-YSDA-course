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

<div class="outline-item"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Guidance Distillation<br>Consistency Models<br>Distribution Matching Distillation</div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 0
id: outline-diffusion-model-distillation
section: "Diffusion Model Distillation"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Guidance Distillation<br>Consistency Models<br>Distribution Matching Distillation</div></div></div>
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
clicks: 0
id: outline-guidance-distillation
section: "Guidance Distillation"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub"><strong>Guidance Distillation</strong><br>Consistency Models<br>Distribution Matching Distillation</div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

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
clicks: 2
id: setup-shortcut-networks
class: theorems
---

# Distilling a diffusion model into a one-step generator

Draw one noise sample $\bx_T\sim p_T$. The diffusion teacher uses its pretrained score $\bs_{\bphi}$ to follow the PF-ODE from this noise to a sample $\bx^\star$.

<table class="shortcut-samplers">
<thead><tr><th>Sampler</th><th>Input</th><th>Computation</th><th>Output</th></tr></thead>
<tbody>
<tr>
<th>PF-ODE solver</th>
<td>

$\bx_T$

</td>
<td>

$\longrightarrow \bx_{T-h} \longrightarrow \bx_{T-2h} \longrightarrow \cdots \longrightarrow$

</td>
<td>

$\bx^\star$

</td>
</tr>
<tr v-click="1">
<th>Student network</th>
<td>

$\bx_T$

</td>
<td>

$\xrightarrow{\qquad\text{one network call}\qquad}$

</td>
<td>

$\hat{\bx}$

</td>
</tr>
</tbody>
</table>

<div v-click="1">

The student takes the same noise as input and returns a **finished sample** $\hat{\bx}$ directly.

</div>

<div class="block" v-click="2">

## What should the student match?

- **Consistency Models** predict the same endpoint $\bx^\star$ from any point $(\bx_t,t)$ on the teacher's trajectory.
- **Distribution Matching Distillation** trains the student to match $\pd$ across many noise draws.

</div>

<style>
.shortcut-samplers :is(th, td):nth-child(3) { text-align: center; }
</style>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a> · <a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

---
clicks: 0
id: outline-2
section: "Consistency Models"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Guidance Distillation<br><strong>Consistency Models</strong><br>Distribution Matching Distillation</div></div></div>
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
clicks: 1
id: skip-connection-parameterization
class: theorems
---

# Skip-connection parameterization

<div class="block">

## Parameterization

We parametrize the consistency model to guarantee the boundary condition $f_{\btheta}(\bx_{\epsilon},\epsilon)=\bx_{\epsilon}$

$$
f_{\btheta}(\bx,t)=c_{\text{skip}}(t)\,\bx+c_{\text{out}}(t)\,F_{\btheta}(\bx,t).
$$

- $F_{\btheta}(\bx,t)$ — free-form neural network.
- $c_{\text{skip}}(t),\,c_{\text{out}}(t)$ — differentiable scalar weights with $c_{\text{skip}}(\epsilon)=1$ and $c_{\text{out}}(\epsilon)=0$.

</div>
<div v-click="1">

## Boundary value at the cutoff

$$
f_{\btheta}(\bx_{\epsilon},\epsilon)
=1\cdot\bx_{\epsilon}+0\cdot F_{\btheta}(\bx_{\epsilon},\epsilon)
=\bx_{\epsilon}.
$$

The skip connection returns the input at the cutoff for every choice of network parameters.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: skip-connection-coefficients
class: theorems
---

# Skip and output weights across noise levels

$$
f_{\btheta}(\bx,t)={\color{#007f82}c_{\text{skip}}(t)}\,\bx+{\color{#8854c0}c_{\text{out}}(t)}\,F_{\btheta}(\bx,t).
$$

Song et al. adapt the fixed weights of the EDM denoiser so that $c_{\text{skip}}(\epsilon)=1$ and $c_{\text{out}}(\epsilon)=0$.

$$
{\color{#007f82}c_{\text{skip}}(t)}=\frac{\sigma_{\text{data}}^2}{(t-\epsilon)^2+\sigma_{\text{data}}^2},
\qquad
{\color{#8854c0}c_{\text{out}}(t)}=\frac{\sigma_{\text{data}}(t-\epsilon)}{\sqrt{t^2+\sigma_{\text{data}}^2}}.
$$

Here $t$ is the noise standard deviation. The plot uses $\epsilon=0.002$ and data standard deviation $\sigma_{\text{data}}=0.5$.

<div class="columns" style="grid-template-columns:0.93fr 1.07fr;margin-top:18px">
<div>

<img src="/figs/consistency-coefficients.svg" alt="At the cutoff, the skip weight starts at one and the output weight at zero. As noise increases, the skip weight falls toward zero and the output weight rises toward 0.5." style="display:block;width:100%;height:auto" />

<div v-click="1">

At high noise, the skip estimate vanishes. The residual approaches $x_0$, so $c_{\text{out}}\to\sigma_{\text{data}}$.

</div>
</div>
<div v-click="1">

## Origin of the weights in EDM ($\epsilon=0$)

Take one centered data coordinate $x_0$ and add independent noise $z\sim\cN(0,1)$, giving $x_t=x_0+t z$. The skip estimate $a x_t$ leaves residual variance

$$
V(a)=\operatorname{Var}(x_0-a x_t)=(1-a)^2\sigma_{\text{data}}^2+a^2 t^2.
$$

EDM chooses $c_{\text{skip}}$ to minimize $V(a)$. It sets $c_{\text{out}}=\sqrt{V(c_{\text{skip}})}$ so the network predicts a residual normalized to unit variance.

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2206.00364">Karras T. et al. Elucidating the Design Space of Diffusion-Based Generative Models, 2022</a> · <a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

<!-- In EDM, differentiating V(a) gives a = sigma_data² / (sigma_data² + t²). At this optimum the residual standard deviation is sigma_data t / sqrt(sigma_data² + t²). The consistency model targets the PF-ODE endpoint at epsilon. Song et al. adapt the EDM weights by shifting t in the denominator of the skip weight and in the numerator of the output weight. The denominator of the output weight still uses t. At high noise the factor (t - epsilon) / sqrt(t² + sigma_data²) tends to one. -->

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

Consistency distillation trains the student to predict the **same final code** along each trajectory.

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

<!-- The decoder runs once after the final latent prediction. Each column shows a separate sampling run from the same seed. The time grid and injected noise can change the pose. Use the eyes and fur to discuss what extra calls can recover in this example. The full prompt is “a red fox sitting in fresh snow, soft morning light, wildlife photograph”. The first three frames of the source strip use the same LCM-LoRA adapter and guidance scale 1. -->

---
clicks: 0
id: outline-3
section: "Distribution Matching Distillation"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Guidance Distillation<br>Consistency Models<br><strong>Distribution Matching Distillation</strong></div></div></div>
<div class="outline-item"><span>02</span><div>Course Overview</div></div>

</div>

---
clicks: 4
id: one-step-generator
class: theorems interactive-slide
---

# Matching output distributions with a one-step generator

Given the same prompt and seed, must the student draw the same fox as the teacher?

<div class="block" v-click="1">

Suppose the data contain just two equally likely images of the fox, facing left $(-1)$ or right $(+1)$.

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

## Add paired regression to step 3

Use fresh noise for matching. On stored pairs, measure the perceptual distance with LPIPS.

$$
\cL_{\text{DMD}}(\btheta)
=\underbrace{\bbE_t[w(t)D_t(\btheta)]}_{\cL_{\text{match}}}
+\lambda_{\text{reg}}\,\underbrace{\bbE_{(\bz,\bx^\star)}
\bigl[\operatorname{LPIPS}\bigl(\bG_{\btheta}(\bz),\bx^\star\bigr)\bigr]}_{\cL_{\text{reg}}}.
$$

In this example, the student recovers both modes. **Can we stabilize training without costly pairs?**

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a> · Plots by Yin et al., cropped (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</div>

<!-- Step 3 uses both scores at the student's noisy image. The teacher has not had to generate a target for that seed. In Figure 3, both runs start from the same initialization. With the matching loss alone, the samples spread out near one mode but miss the other. The authors also observed a loss of diversity in images. In Figure 5b, many seeds produced similar gray cars. In the fox example this would correspond to almost every draw facing the same way.

The teacher now has a second role. If it would draw a different car for a given seed, its image gives the student a direct target even when the learned score is inaccurate. The generator update includes the LPIPS gradient. The score update in step 4 and one-step sampling stay the same. Regression helped stabilize training in these experiments.

For this VE example, keep w(t) fixed. The original implementation also normalizes the generator update per sample. Use the same class label for both members of a conditional pair. For class-conditional CIFAR-10, DMD used 100,000 pairs from an 18-step Heun sampler. That offline cost motivates asking whether the pairs are necessary. -->

---
clicks: 2
id: dmd-training-diagram
class: theorems
---

# Two network updates in DMD

<img src="/figs/dmd-fig2.png" alt="A one-step generator draws an eagle. Two denoisers process the same noisy eagle to estimate the matching gradient. Stored teacher images supply the regression targets." style="display:block;width:100%;height:auto" />

<div class="columns" style="margin-top:16px">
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

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a> · Illustration by Yin et al. (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>)</div>

<!-- Start with the generated eagle. The two images labeled real score and fake score show denoised predictions for the same noisy image. Their difference gives the score difference up to a noise-dependent factor. The matching and regression updates use separate batches. Only the green path requires stored teacher outputs. What happens if we remove it? -->

---
clicks: 3
id: dmd2-improvements
class: theorems
---

# DMD2 trains without paired teacher outputs

Without paired regression, step 3 updates the generator using the difference between two score estimates.

$$
\underbrace{\bs_{\bphi}(\bx_t,t)}_{\text{data score}}
-
\underbrace{\bs_{\bpsi}(\bx_t,t)}_{\text{student score}}
$$

<div class="block" v-click="1">

## The score network can fall behind the generator

Suppose a generator update makes $q_{\btheta,t}=p_t$. The true scores cancel. If $\bs_{\bpsi}$ still describes the **previous** student distribution, the next update can push the student away from $p_t$.

</div>
<div class="block" v-click="2">

**DMD2 repeats step 4.** Hold $\bG_{\btheta}$ fixed and use a fresh batch of student images for each update of $\bs_{\bpsi}$.

<table>
<thead><tr><th>Paired regression</th><th>Score network updates per generator update</th><th>FID ↓ on ImageNet 64 × 64</th></tr></thead>
<tbody>
<tr><td>Yes (DMD)</td><td>1</td><td>2.62</td></tr>
<tr><td>No</td><td>1</td><td>3.48</td></tr>
<tr v-click="3"><td>No</td><td><strong>5</strong></td><td><strong>2.61</strong></td></tr>
</tbody>
</table>

</div>
<div class="takeaway" v-click="3">

The extra training updates restored DMD's FID **without pairs**. Sampling still takes **one generator call**.

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a></div>

<!-- Remove the green path from the previous diagram. The frozen teacher still estimates the data score on the noisy student image. We no longer run its ODE sampler to produce a target for each seed.

Point to the second term. Each generator update can change the distribution that this network has to learn. Even with an exact teacher, an outdated student score can give a nonzero difference at a perfect match. Which update in the diagram would you repeat? Give the blue path more steps before following the red path again.

Use the first three rows of the ImageNet ablation in Table 3. Lower FID is better. Dropping regression alone raises FID from 2.62 to 3.48. What would you expect if we gave the score network five updates between generator updates? Reveal the last row. The FID of 2.61 is essentially the same as DMD's 2.62. This comparison isolates the effect of the update schedule. Five is the setting the authors tested here.

At sampling time, we only need the generator. We can now draw a whole image in one call without ever evaluating its density. How did we get here from a table of probabilities for binary images? -->

---
clicks: 0
id: outline-5
section: "Course Overview"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Diffusion Model Distillation<div class="outline-sub">Guidance Distillation<br>Consistency Models<br>Distribution Matching Distillation</div></div></div>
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

# Score matching learns which way density increases

The **score** is a local direction, the gradient of log density. Adding Gaussian noise to data gives us a target for learning it at each noise level.

$$
\bx_\sigma=\bx+\sigma\bepsilon,\qquad
\bx\sim\pd,\quad\bepsilon\sim\cN(0,\bI).
$$

<div v-click="1">

Regress on $-\bepsilon/\sigma$ given $\bx_\sigma$. The best squared-error prediction averages over clean examples that could have produced the observation.

$$
\bbE\!\left[-\frac{\bepsilon}{\sigma}\,\middle|\,\bx_\sigma\right]
=\nabla_{\bx_\sigma}\log q(\bx_\sigma).
$$

</div>
<div v-click="2">

<img class="figure-top" style="height:145px" src="/figs/multi_scale.jpg" alt="Two clusters become increasingly blurred as Gaussian noise increases from left to right." />

To sample, read the figure **right to left**. Annealed Langevin dynamics combines the learned score with fresh noise at each step and gradually lowers the noise level.

</div>

<div class="source"><a href="https://arxiv.org/abs/1907.05600">Song Y., Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019</a><br>Image credit: <a href="https://yang-song.net/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

---
clicks: 2
id: diffusion-models-l7-l8
class: theorems
---

# Gaussian diffusion turns generation into denoising

Start with data $\bx_0$. A fixed forward chain gradually removes its signal. A single noise draw gives a training example at any chosen step $t$.

$$
\bx_t=\sqrt{\bar\alpha_t}\,\bx_0+\sqrt{1-\bar\alpha_t}\,\bepsilon,
\qquad \bepsilon\sim\cN(0,\bI).
$$

<div class="block" v-click="1">

## What does the network predict?

The noisy states are the latents of a **hierarchical VAE** with a fixed encoder. Its ELBO trains the reverse transitions. The DDPM simple loss drops the ELBO weights and trains the network to predict the added noise.

$$
\cL_{\text{simple}}=\bbE_{t,\bx_0,\bepsilon}
  \bigl\|\bepsilon-\bepsilon_{\btheta}(\bx_t,t)\bigr\|^2.
$$

</div>
<div class="takeaway" v-click="2">

Rescaling the prediction by $-1/\sqrt{1-\bar\alpha_t}$ estimates the noisy-data score. Starting from Gaussian noise, DDPM uses its denoiser to set the mean of each Gaussian reverse step.

</div>

<div class="source"><a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020</a></div>

---
clicks: 2
id: overview-denoiser-sampling
class: theorems
---

# What can we change with a trained denoiser?

At each noise level the network predicts $\bepsilon_{\btheta}(\bx_t,t)$. We can choose how to step from that prediction and, for a conditional model, how strongly to use a prompt.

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

---
clicks: 1
id: overview-continuous-normalizing-flows
class: theorems
---

# Continuous normalizing flows move probability with a velocity field

Recall the invertible map in a normalizing flow. A smooth velocity field can build that map from many small movements.

$$
\frac{d\bx(t)}{dt}=\bv_{\btheta}(\bx(t),t),
\qquad
\frac{d}{dt}\log p_t(\bx(t))=-\diver\bv_{\btheta}(\bx(t),t).
$$

<img class="figure-bottom" src="/figs/cnf_flow.png" alt="Trajectories transport a cloud of probability from its initial density to a final density with three peaks." />

<div class="takeaway" v-click="1">

Integrate the velocity to generate a sample. Track the divergence along the same trajectory to evaluate the change in log density and fit the flow by likelihood.

</div>

<div class="source"><a href="https://arxiv.org/abs/1806.07366">Chen R. T. Q. et al. Neural Ordinary Differential Equations, 2018</a> · <a href="https://arxiv.org/abs/1810.01367">Grathwohl W. et al. FFJORD: Free-form Continuous Dynamics for Scalable Reversible Generative Models, 2018</a></div>

---
clicks: 1
id: continuous-dynamics-sde-l9-l10
class: theorems
---

# A diffusion and an ODE can follow the same densities

The forward SDE $d\bx=\bff(\bx,t)\,dt+g(t)\,d\bw$ includes the VE process for NCSN and the VP limit of DDPM. To generate, move from noise at $T$ to data at $0$ using $\bs=\nabla_{\bx}\log p_t(\bx)$.

<div class="columns">
<div>

## Reverse SDE

$$
d\bx=[\bff-g^2\bs]\,dt+g\,d\bar{\bw}
$$

Fresh noise at each step.

</div>
<div>

## Probability flow ODE

$$
d\bx=\bigl[\bff-\tfrac12 g^2\bs\bigr]\,dt
$$

One trajectory per initial point.

</div>
</div>

<div v-click="1">

<img class="figure-top" style="height:235px" src="/figs/probability_flow.png" alt="Smooth white ODE paths and jagged colored SDE paths over the same time-dependent density." />

With the exact score and the same terminal distribution $p_T$, both give the same marginal $p_t$ at each time. The probability flow ODE connects **score-based diffusion** to **continuous normalizing flows**.

</div>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a></div>

<!-- The SDE uses the forward drift f(x,t), scalar diffusion coefficient g(t) and a reverse-time Wiener process. The sign convention is dt < 0 for both backward solves. In the figure, data are on the left at time zero. -->

---
clicks: 2
id: flow-matching-l10-l11
class: theorems
---

# Flow matching learns the velocity directly

The probability flow ODE gets its velocity from a score. **Conditional flow matching** uses paths with known velocities as training examples. For rectified flow, pair independent noise $\bx_0\sim\cN(0,\bI)$ and data $\bx_1\sim\pd$. Time now runs from noise to data.

$$
\bx_t=(1-t)\bx_0+t\bx_1
\qquad\Longrightarrow\qquad
\frac{d\bx_t}{dt}=\bx_1-\bx_0.
$$

<div class="block" v-click="1">

## One pair supplies one regression target

Fit $\bv_{\btheta}(\bx_t,t)$ to $\bx_1-\bx_0$. Different pairs can pass through the same region. The best squared-error prediction is their average velocity at the current state.

$$
\bv^*(\bx,t)=\bbE[\bx_1-\bx_0\mid\bx_t=\bx].
$$

</div>
<div class="takeaway" v-click="2">

The target is available without an ODE solve during training. To generate, draw fresh noise and integrate the learned field. Its trajectories can curve even though the training pairs follow straight lines.

</div>

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022</a> · <a href="https://arxiv.org/abs/2209.03003">Liu X., Gong C., Liu Q. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow, 2022</a></div>

---
clicks: 2
id: discrete-diffusion-l12-l13
class: theorems
---

# Discrete diffusion learns to restore tokens

Replace Gaussian noise with a **categorical transition**. A matrix $\bQ_t$ can replace a token at random or send it to an absorbing mask. The reverse model predicts from the whole corrupted sequence.

<div class="block" v-click="1">

## A masked example supplies its own targets

<div class="token-sequence" style="grid-template-columns:repeat(6,1fr)"><span>We</span><span>flew</span><span>to</span><span class="masked-token">[MASK]</span><span>York</span><span class="masked-token">[MASK]</span></div>

The clean targets are **New** and **City**. In masked diffusion (MDLM), copying visible tokens and matching the unmasking probability turns the ELBO into weighted cross-entropy on the masked positions.

</div>
<div class="takeaway" v-click="2">

Start fully masked. Predict at every masked position, reveal some tokens, then predict again. A word revealed in one step becomes context for the next.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a> · <a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a></div>

---
clicks: 1
id: course-roadmap
---

# What replaced the table of joint probabilities?

| What the model learns | What supplies the training signal? | How do we draw a complete sample? |
|---|---|---|
| **Conditional probabilities** | The next token given a prefix (AR), or hidden tokens given visible ones (masked diffusion). | Draw tokens in stages. Each draw adds context. |
| **A map or decoder** | Exact likelihood (normalizing flow), a lower bound (VAE), or a discriminator comparing samples (GAN). | Draw a latent code and transform or decode it. |
| **A score or velocity field** | The noise added to a data point (DDPM), or the displacement from noise to data (rectified flow). | Start from noise. Use the score in reverse dynamics or integrate the velocity. |

<div class="block" v-click="1">

These choices can work together. In **VQ-VAE**, an autoregressive model draws the codes that a decoder turns into an image. How could two methods work together to generate a sentence?

</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

---
clicks: 2
id: overview-block-diffusion-synthesis
class: theorems
---

# How should we generate these six words?

<img src="/figs/block-factorization.svg" alt="We flew to New York City, grouped into six one-token factors, two three-token factors, or one six-token factor." style="display:block;width:100%;max-width:1060px;margin:12px auto" />

<div class="block" v-click="1">

In the middle row, **autoregression** supplies the prefix “We flew to”. **Masked diffusion** fills the next block using both the prefix and any words already visible inside that block.

</div>
<div class="takeaway" v-click="2">

We began with $2^{784}$ possible images. A generative model can represent such a joint distribution by **a rule for drawing one sample**. Choose the rule so that observed examples tell us how to fit it.

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025</a></div>

---
clicks: 0
id: summary
class: summary
---

# Summary

- **Guidance distillation** trains a student to predict the teacher's guided noise estimate in one call. This reduces the cost per step while keeping the same number of steps.
- **Consistency models** predict the same endpoint $\bx_\epsilon$ along a PF-ODE trajectory, so $df_{\btheta}/dt=0$ and $f_{\btheta}(\bx_\epsilon,\epsilon)=\bx_\epsilon$. Distillation matches predictions at two points on the teacher's trajectory.
- **Latent consistency models** predict the endpoint in latent space. After one or a few student calls, the decoder maps the final code to an image.
- **Distribution Matching Distillation** evaluates the frozen teacher and a learned score network on the same noisy student output. Their score difference guides the generator. **DMD2** drops paired regression and updates the score network more often to track the changing generator.
- A model can represent a high-dimensional distribution by learning how to draw a sample. Block diffusion generates blocks in order and denoises the tokens within each block.
