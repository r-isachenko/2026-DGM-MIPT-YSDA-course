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
id: recap-discrete-diffusion-lecture-12
class: theorems
---

# Recap: Discrete Diffusion (Lecture 12)

<div class="block">

## ELBO

$$
\begin{aligned}
\cL_{\bphi,\btheta}(\bx)
&={\color{olive}\bbE_{q(\bx_1|\bx_0)}\log\pt(\bx_0|\bx_1)}
-{\color{#8854c0}\KL\bigl(q(\bx_T|\bx_0)\|p(\bx_T)\bigr)}\\
&\quad-{\color{teal}\sum_{t=2}^T\underbrace{\bbE_{q(\bx_t|\bx_0)}\KL\bigl(q(\bx_{t-1}|\bx_t,\bx_0)\|\pt(\bx_{t-1}|\bx_t)\bigr)}_{\cL_t}}
\end{aligned}
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al., Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 0
id: recap-discrete-diffusion-lecture-12-2
class: theorems
---

# Recap: Discrete Diffusion (Lecture 12)

<div class="block">

## Discrete conditioned reverse distribution

$$
q(\bx_{t-1}|\bx_t,\bx_0)
=\Cat\left(\frac{\bQ_t^\top\bx_t\odot\bQ_{1:t-1}\bx_0}{\bx_t^{\top}\bQ_{1:t}\bx_0}\right).
$$

</div>

- Both $q(\bx_{t-1}|\bx_t,\bx_0)$ and $q(\bx_t|\bx_0)$ are known analytically from the forward process.
- The reverse process $\pt(\bx_{t-1}|\bx_t)$ is a learned categorical distribution:

$$
\pt(\bx_{t-1}|\bx_t)=\Cat\bigl(\bpi_{\btheta}(\bx_t,t)\bigr).
$$

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al., Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 0
id: recap-discrete-diffusion-lecture-12-3
class: theorems
---

# Recap: Discrete Diffusion (Lecture 12)

<div class="block">

## ELBO term

$$
\cL_t=\bbE_{q(\bx_t|\bx_0)}\KL\bigl(q(\bx_{t-1}|\bx_t,\bx_0)\,\|\,\pt(\bx_{t-1}|\bx_t)\bigr).
$$

</div>
<div class="block">

## Categorical KL

$$
\KL\bigl(\Cat(\bq)\,\|\,\Cat(\bp)\bigr)=\sum_{k=1}^Kq_k\log\frac{q_k}{p_k}=\Ent(\bq,\bp)-\Ent(\bq).
$$

- $\Ent\bigl(q(\bx_{t-1}|\bx_t,\bx_0)\bigr)$ is a constant w.r.t. $\btheta$.
- $\Ent(\bq,\bp)=-\sum_kq_k\log p_k$ is a **cross-entropy loss**.

</div>

$$
\cL_t=\bbE_{q(\bx_t|\bx_0)}\Ent\Bigl(q(\bx_{t-1}|\bx_t,\bx_0),\,\pt(\bx_{t-1}|\bx_t)\Bigr)+\text{const},
\qquad t=2,\ldots,T.
$$

<div class="takeaway">

In discrete diffusion, $\cL_t$ is the **expected cross-entropy** between the forward posterior and the reverse model's prediction for the token at step $t-1$, plus a constant independent of $\btheta$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al., Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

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

$$
q(\bX_t|\bX_{t-1})=\prod_{i=1}^m q(\bx_t^i|\bx_{t-1}^i)=\Cat(\bQ_t\bX_{t-1})
$$

- We assume that tokens take independent Markov steps given $\bX_{t-1}$ and that all positions share $\bQ_t$.

</div>

<div class="columns">
<div>

## Conditioned Reverse Distribution

$$
q(\bX_{t-1}|\bX_t,\bX_0)=\prod_{i=1}^m q(\bx_{t-1}^i|\bx_t^i,\bx_0^i).
$$

</div>

<div>

## Reverse Model for Sequence

$$
\pt(\bX_{t-1}|\bX_t)=\prod_{i=1}^m\pt(\bx_{t-1}^i|{\color{#8854c0}\bX_t}).
$$

- Each factor $\pt(\bx_{t-1}^i|{\color{#8854c0}\bX_t})$ conditions on the entire noisy sequence ${\color{#8854c0}\bX_t}$.

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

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

At $t-1$, a fraction $\bar\alpha_{t-1}$ of tokens are still clean. Step $t$ masks a fraction $\beta_t$ of them.

Given $\bx_t=\be_m$, the probability that the first mask occurred at step $t$ is
$\displaystyle \rho_t=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t}$.

The network uses the entire noisy sequence $\bX_t$ to predict a distribution over non-mask tokens.

With a reverse model that copies visible tokens and matches the unmasking probability, the absorbing ELBO weights the cross-entropy for each masked position's original token by $\rho_t$.

$$
\cL_t=\bbE_{q(\bX_t|\bX_0)}\!\left[
\rho_t\sum_{i=1}^m[\bx_t^i=\be_m]\,\big[-\log\pt(\bx_0^i|\bX_t)\big]
\right].
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a> <a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 0
id: recap-masked-diffusion-language-model
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Algorithm: Masked Diffusion Language Model (MDLM)

For $\lambda\sim U(0,1)$, multiply the **sum of masked-token cross-entropies** by $1/\lambda$.

$$
\cL={\color{#8854c0}\frac{1}{\lambda}}\sum_{i=1}^m[\bx_{{\color{#8854c0}\lambda}}^i=\be_m]\,\big[-\log\pt(\bx_0^i|\bX_{{\color{#8854c0}\lambda}})\big].
$$

Later steps condition on revealed tokens, allowing dependent choices.
The absorbing sampler keeps revealed tokens fixed.

</div>
<div class="block">

## A connection between training objectives

With independent masking and a **time-independent predictor**, the continuous masked-diffusion objective equals the average autoregressive loss over **uniformly random token orders**.

The predictor uses visible tokens and their positions, without a separate time input.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a> <a href="https://arxiv.org/abs/2406.03736">Ou J. et al. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data, 2024</a></div>

---
clicks: 0
id: recap-block-diffusion
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Autoregression over Blocks

Split the $m$ tokens into $B$ consecutive blocks of size $s$. For block $I_b$, the clean prefix is $\bX_0^{<b}$.

$$
\pt(\bX_0)=\prod_{b=1}^{B}
\underbrace{\pt\bigl(\bX_0^{I_b}\mid\bX_0^{<b}\bigr)}_{\text{masked diffusion within block }b}
$$

</div>
<div class="block">

## Sampling

1. Initialize the prefix with the prompt. Fill the next block with $s$ masks.
2. Denoise with MDLM given the prefix. Predict masked tokens in parallel and copy visible tokens.
3. Append the completed block and repeat. Stop at the end-of-sequence token or the length limit.

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025.</a></div>

---
clicks: 3
id: setup-where-pf-ode-solvers-floor
class: theorems
---

# Setup: where PF-ODE solvers floor

<div class="block">

## Recall: probability flow ODE

$$
d\bx=\left[\bff(\bx,t)-\tfrac12g^2(t)\,\bs(\bx,t)\right]dt,\quad\bs(\bx,t)=\nabla_{\bx}\log p_t(\bx).
$$

</div>
<ul>
<li v-click="1">

Plugging $\bs_{\btheta}$ into the PF-ODE and using a high-order $\ODESolve$ (Heun, RK) brings the number of steps from $100$–$1000$ down to $20$–$50$.

</li>
<li v-click="2">

Each step still costs one network call — truncation error compounds along the trajectory.

</li>
<li v-click="3">

Can we go further — to **1**–**4** steps?

</li>
</ul>

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020</a></div>

---
clicks: 2
id: setup-shortcut-networks
class: theorems
---

# Setup: shortcut networks

- Idea: **learn a shortcut network** that compresses many ODE-solver steps into one.
- It maps any $(\bx_t,t)$ directly to the data-side endpoint of the same PF-ODE trajectory — one network call instead of many.

<div class="block" v-click="1">

## Two approaches in this lecture

- **Consistency Models** — enforce *self-consistency* along PF-ODE trajectories (per-sample mapping).
- **Distribution Matching Distillation** — match the *distributions* of generator and data via score differences (population-level).

</div>
<div v-click="2">

Both reuse a pretrained score $\bs_{\bphi}$ as a teacher.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 0
id: outline
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Consistency Models</div></div>
<div class="outline-item"><span>02</span><div>Distribution Matching Distillation</div></div>
<div class="outline-item"><span>03</span><div>Course Overview</div></div>

</div>

---
clicks: 0
id: outline-2
section: "Consistency Models"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Consistency Models</div></div>
<div class="outline-item"><span>02</span><div>Distribution Matching Distillation</div></div>
<div class="outline-item"><span>03</span><div>Course Overview</div></div>

</div>

---
clicks: 0
id: consistency-function-an-ode-perspective
class: theorems
---

# Consistency function: an ODE perspective

<div class="block">

## Goal

Learn a one-step generator $f_{\btheta}:(\bx_t,t)\mapsto\bx_{\epsilon}$ that pulls any noisy $\bx_t$ on a PF-ODE trajectory back to its data endpoint $\bx_{\epsilon}$, $t\in[\epsilon,T]$.

</div>
<div style="color:gray">

$\epsilon>0$ is a small numerical cutoff — the score $\bs(\bx,t)$ blows up as $t\to0$, so we stop one $\epsilon$-step short and treat $\bx_{\epsilon}\approx\bx_0$ as the data sample.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: consistency-function-an-ode-perspective-2
class: theorems
---

# Consistency function: an ODE perspective

<div class="block">

## Specification: ODE problem along the trajectory

$$
\underbrace{\frac{d}{dt}\,f_{\btheta}(\bx_t,t)=0}_{\text{differential form: constant along PF-ODE}},
\qquad
\underbrace{f_{\btheta}(\bx_{\epsilon},\epsilon)=\bx_{\epsilon}}_{\text{boundary: value pinned at }t=\epsilon}.
$$

</div>
<div v-click="1">

Together the two conditions pin $f_{\btheta}$ uniquely: a function that is constant on each trajectory and equals $\bx_{\epsilon}$ at the data-side end must equal $\bx_{\epsilon}$ *everywhere* on that trajectory.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: consistency-function-an-ode-perspective-3
class: theorems
---

# Consistency function: an ODE perspective

$$
f_{\btheta}(\bx_t,t)=\bx_{\epsilon},\quad t\in[\epsilon,T]
$$

<img src="/figs/pfode-fig1.png" alt="Consistency function maps points of a probability-flow trajectory to the data-side endpoint" style="width:100%;height:280px;object-fit:contain" />

<div v-click="1">

- To optimize the differential condition $\tfrac{d}{dt}f_{\btheta}(\bx_t,t)=0$ we need a derivative through the network.
- Integrate it between two times $t,t'$ on the *same* PF-ODE trajectory.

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

At $t=\epsilon$ the skip term passes $\bx$ through and the network term is killed: $f_{\btheta}(\bx_{\epsilon},\epsilon)=\bx_{\epsilon}$ holds *structurally*, for any $\btheta$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: consistency-distillation-cd
class: theorems
---

# Consistency Distillation (CD)

Enforce $df_{\btheta}/dt=0$ as a *finite difference* on adjacent points of the teacher's PF-ODE trajectory. Discretize $[\epsilon,T]$ as $\epsilon=t_1<\dots<t_N=T$; $\bs_{\bphi}(\bx,t)$ — pretrained teacher score.

<div class="block" v-click="1">

## One ODE-solver step on the empirical PF-ODE

$$
\hat\bx_{t_n}^{\bphi}=\bx_{t_{n+1}}+(t_n-t_{n+1})\,\Phi(\bx_{t_{n+1}},t_{n+1};\,\bphi),
$$

one step of $\ODESolve$ for $d\bx/dt=-t\cdot\bs_{\bphi}(\bx,t)$ (Euler: $\Phi=-t\,\bs_{\bphi}$; Heun: average of two stages). The RHS follows from the VE-SDE PF-ODE with $\sigma(t)=t$ ($\bx_t=\bx_0+t\,\bepsilon$): then $\bff\equiv0$, $g^2(t)=2t$, so $\tfrac12g^2(t)=t$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 0
id: consistency-distillation-cd-2
class: theorems
---

# Consistency Distillation (CD)

<div class="block">

## CD loss

$$
\cL_{\text{CD}}(\btheta)=\bbE\left[\lambda(t_n)\,d\bigl(f_{\btheta}(\bx_{t_{n+1}},t_{n+1}),\;f_{\btheta^-}(\hat\bx_{t_n}^{\bphi},t_n)\bigr)\right].
$$

$\lambda(t_n)>0$ — weighting; $d(\bu,\bv)\in\{\|\bu-\bv\|_2^2,\|\bu-\bv\|_1,\text{LPIPS}\}$; $\btheta^-$ — EMA of $\btheta$ (stop-gradient target, prevents collapse).

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 0
id: pseudocode-consistency-distillation
class: theorems
---

# Pseudocode (Consistency Distillation)

<div class="block">

## Training

1. Sample $\bx_0\sim\pd(\bx)$, $n\sim U\{1,N{-}1\}$, $\bepsilon\sim\cN(0,\bI)$.
2. Compute $\bx_{t_{n+1}}=\bx_0+t_{n+1}\,\bepsilon$.
3. Solve one teacher ODE step $\hat\bx_{t_n}^{\bphi}=\bx_{t_{n+1}}+(t_n-t_{n+1})\,\Phi(\bx_{t_{n+1}},t_{n+1};\bphi)$.
4. Compute loss $\cL=\lambda(t_n)\,d\bigl(f_{\btheta}(\bx_{t_{n+1}},t_{n+1}),\;f_{\btheta^-}(\hat\bx_{t_n}^{\bphi},t_n)\bigr)$.
5. Update EMA target $\btheta^-\leftarrow\mu\,\btheta^-+(1-\mu)\,\btheta$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 1
id: pseudocode-consistency-distillation-2
class: theorems
---

# Pseudocode (Consistency Distillation)

<div class="block">

## Sampling (Multi-step)

1. Sample $\bx_T\sim\cN(0,T^2\bI)$; denoise $\bx_0\leftarrow f_{\btheta}(\bx_T,T)$.
2. For $i=1,\dots,M{-}1$: sample $\bepsilon\sim\cN(0,\bI)$, compute $\bx_{\tau_i}=\bx_0+\tau_i\,\bepsilon$, denoise $\bx_0\leftarrow f_{\btheta}(\bx_{\tau_i},\tau_i)$.
3. Return $\bx_0$.

</div>
<div v-click="1">

Multi-step trades a few extra NFEs ($M=2$–$4$) for higher quality; $M=1$ recovers single-step sampling.

</div>

<div class="source"><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

---
clicks: 2
id: latent-consistency-models-lcm
class: theorems
---

# Latent Consistency Models (LCM)

Apply Consistency Distillation to a latent diffusion model (Stable Diffusion).

<div class="block" v-click="1">

## Guided consistency distillation

Absorb classifier-free guidance into $f_{\btheta}$: an augmented function $f_{\btheta}(\bx_t,t,\omega,\bc)$ takes the guidance scale $\omega$ as input. The teacher uses CFG:

$$
\tilde\bs_{\bphi}(\bx_t,t,\omega,\bc)
=(1+\omega)\,\bs_{\bphi}(\bx_t,t,\bc)-\omega\,\bs_{\bphi}(\bx_t,t,\varnothing).
$$

</div>
<div class="block" v-click="2">

## Skipping-step

Enforce consistency over $k$ steps instead of $1$:

$$
f_{\btheta}(\bx_{t_{n+k}},t_{n+k})\approx f_{\btheta^-}(\hat\bx_{t_n},t_n).
$$

Larger SNR gap $\Rightarrow$ stronger training signal.

</div>

<div class="source"><a href="https://arxiv.org/abs/2310.04378">Luo S. et al. Latent Consistency Models, 2023</a></div>

---
clicks: 0
id: outline-3
section: "Distribution Matching Distillation"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Consistency Models</div></div>
<div class="outline-item current"><span>02</span><div>Distribution Matching Distillation</div></div>
<div class="outline-item"><span>03</span><div>Course Overview</div></div>

</div>

---
clicks: 2
id: one-step-generator
class: theorems
---

# One-step generator

<div class="block">

## Setup

Train a generator $G_{\btheta}:\bz\mapsto\bx$, $\bz\sim\cN(0,\bI)$.

</div>
<div class="block" v-click="1">

## Objective

$$
G_{\btheta}\#p(\bz)\approx\pd(\bx).
$$

**Distribution** matching, not per-sample matching.

</div>
<div v-click="2">

- CM ties each $\bz$ to a specific PF-ODE endpoint.
- DMD lets $G_{\btheta}$ re-organize the noise-to-image map — $\bz$ and $G_{\btheta}(\bz)$ need not lie on a teacher trajectory.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

---
clicks: 2
id: kl-gradient-via-score-difference
class: theorems
---

# KL gradient via score difference

Diffuse the generator output: $\bx_t=G_{\btheta}(\bz)+\sigma_t\,\bepsilon$. Let $p_{\text{fake},t}$ and $p_{\text{real},t}$ be the corresponding marginals.

<div class="block" v-click="1">

## Variational score-distillation identity

$$
\begin{aligned}
&\nabla_{\btheta}\,\KL\bigl(p_{\text{fake},t}\,\|\,p_{\text{real},t}\bigr)\\
&\quad=-\,\bbE\left[\bigl(\bs_{\text{real},t}(\bx_t)-\bs_{\text{fake},t}(\bx_t)\bigr)\cdot\nabla_{\btheta}G_{\btheta}(\bz)\right].
\end{aligned}
$$

</div>
<div v-click="2">

- Likelihood-free: only score *differences* matter.
- Integrate over $t$ with weighting $w(t)$ $\Rightarrow$ tractable training signal.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

---
clicks: 2
id: two-score-networks
class: theorems
---

# Two score networks

<div class="block">

## Real score (frozen)

$\bs_{\text{real},t}=\bs_{\bphi}(\bx_t,t)$: the pretrained teacher.

</div>
<div class="block" v-click="1">

## Fake score (online)

$\bs_{\text{fake},t}=\bs_{\bpsi}(\bx_t,t)$: a *second* score network trained online with denoising score matching on samples from the current $G_{\btheta}$.

Tracks $p_{\text{fake}}$ as the generator evolves.

</div>
<div class="block" v-click="2">

## Alternating optimization

1. Update $\bs_{\bpsi}$ on a batch from $G_{\btheta}$ (score matching).
2. Update $G_{\btheta}$ with the score-difference gradient.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

---
clicks: 2
id: dmd1-total-loss
class: theorems
---

# DMD1: total loss

<div class="block">

## Total objective

$$
\cL_{\text{DMD}}(\btheta)=\cL_{\text{KL-grad}}(\btheta)+\lambda_{\text{reg}}\,\cL_{\text{reg}}(\btheta).
$$

</div>
<div class="block" v-click="1">

## Regression term

$$
\cL_{\text{reg}}(\btheta)=\bbE_{(\bz,\bx^\star)}\|G_{\btheta}(\bz)-\bx^\star\|^2,
$$

on a few hundred precomputed $(\bz,\bx^\star)$ pairs ($\bx^\star$ = teacher's PF-ODE output for $\bz$).

</div>
<div v-click="2">

Interpretation: regression anchors $G_{\btheta}$ near the teacher's deterministic map; the KL-gradient term then re-shapes the *distribution* of outputs.

</div>

<div class="source"><a href="https://arxiv.org/abs/2311.18828">Yin T. et al. One-step Diffusion with Distribution Matching Distillation, 2023</a></div>

---
clicks: 4
id: dmd2-improvements
class: theorems
---

# DMD2: improvements

Three changes over DMD1:

<ul>
<li v-click="1">

**GAN loss**: a discriminator on real images corrects the bias from an imperfect $\bs_{\bpsi}$.

</li>
<li v-click="2">

**No regression**: removes the need for precomputed $(\bz,\bx^\star)$ pairs; simpler pipeline.

</li>
<li v-click="3">

**Multi-step generator**: $G_{\btheta}$ becomes a $4$-step network, recovering quality lost at the strict $1$-step setting.

</li>
</ul>
<div v-click="4">

Closes most of the quality gap between distilled and full-step diffusion.

</div>

<div class="source"><a href="https://arxiv.org/abs/2405.14867">Yin T. et al. Improved Distribution Matching Distillation for Fast Image Synthesis, 2024</a></div>

---
clicks: 0
id: outline-5
section: "Course Overview"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Consistency Models</div></div>
<div class="outline-item"><span>02</span><div>Distribution Matching Distillation</div></div>
<div class="outline-item current"><span>03</span><div>Course Overview</div></div>

</div>

---
clicks: 0
id: course-overview-problem-statement
class: theorems
---

# Course Overview: Problem Statement

<div class="block">

## Goal

Learn a generative model $\pt(\bx)$ that matches the data distribution $\pd(\bx)$.

</div>
<div class="block">

## Three lenses on the same problem

- **Divergence minimization** (L1, L5):

$$
\min_{\btheta}D\left(\pd\,\|\,\pt\right)\qquad(\text{KL, JS, Wasserstein, }\dots)
$$

- **Likelihood-based** (L1–L4, L7–L8): maximize $\log\pt(\bx)$<br>(AR, NF, VAE, diffusion as hierarchical VAE).
- **Score-based** (L6–L10): learn $\nabla_{\bx}\log p(\bx)$<br>(SM / NCSN, DDPM, score-based SDE).

</div>

---
clicks: 0
id: course-roadmap
---

# Course Roadmap

<TaxonomyDiagram class="taxonomy" />

---
clicks: 0
id: likelihood-based-exact-approximate-density-l1-l4
class: theorems
---

# Likelihood-based: Exact & Approximate Density (L1–L4)

<div class="block">

## Autoregressive (L1)

$$
\pt(\bx)=\prod_{j=1}^m\pt(x_j|\bx_{1:j-1})\qquad\text{exact likelihood, sequential sampling}
$$

</div>
<div class="block">

## Normalizing Flows (L2)

$$
\bx=\bff_{\btheta}(\bz),\qquad\log\pt(\bx)=\log p(\bz)+\log\!\left|\det\frac{\partial\bz}{\partial\bx}\right|
$$

</div>
<div class="block">

## VAE / VQ-VAE (L3–L4)

$$
\log\pt(\bx)\ge\bbE_{q_{\bphi}(\bz|\bx)}\log\pt(\bx|\bz)-\KL\bigl(q_{\bphi}(\bz|\bx)\,\|\,p(\bz)\bigr)
$$

- Amortized inference + reparametrization trick.
- ELBO surgery $\Rightarrow$ optimal prior; VQ-VAE with discrete latents.

</div>

---
clicks: 0
id: implicit-score-based-foundations-l5-l6
class: theorems
---

# Implicit & Score-based Foundations (L5–L6)

<div class="block">

## GAN / WGAN (L5)

- Implicit $\pt$, adversarial min-max

$$
\min_{\btheta}\max_{\bphi}\;\bbE_{\pd}\log D_{\bphi}(\bx)+\bbE_{p(\bz)}\log\bigl(1-D_{\bphi}(G_{\btheta}(\bz))\bigr)
$$

- Optimal discriminator $\Rightarrow$ JSD; WGAN uses Wasserstein distance via Kantorovich–Rubinstein duality.
- Evaluation tools: FID, Precision/Recall, CLIP score, human eval.

</div>
<div class="block">

## Score Matching / NCSN (L6)

- Learn $\bs_{\btheta}(\bx)\approx\nabla_{\bx}\log\pd(\bx)$ via denoising SM.
- Sample with (annealed) Langevin dynamics over multiple noise scales.

</div>

---
clicks: 0
id: diffusion-models-l7-l8
class: theorems
---

# Diffusion Models (L7–L8)

<div class="block">

## Gaussian diffusion (L7)

- Forward $q(\bx_t|\bx_{t-1})$, direct sampling $q(\bx_t|\bx_0)=\cN(\sqrt{\bar\alpha_t}\bx_0,(1-\bar\alpha_t)\bI)$.
- Diffusion as hierarchical VAE; ELBO splits into reconstruction $+$ prior KL $+$ $\sum_t\cL_t$.

</div>
<div class="block">

## DDPM (L8)

$$
\cL_{\text{simple}}=\bbE_{t,\bx_0,\bepsilon}\,\bigl\|\bepsilon-\bepsilon_{\btheta}(\bx_t,t)\bigr\|^2,\qquad\bepsilon_{\btheta}\propto-\sigma_t\bs_{\btheta}
$$

- Equivalent to score-based generative modeling (NCSN-style).

</div>
<div class="block">

## Guidance (L8)

$$
\hat{\bepsilon}_{\btheta}(\bx_t,t,\by)=(1-\gamma)\,\bepsilon_{\btheta}(\bx_t,t,\varnothing)+\gamma\,\bepsilon_{\btheta}(\bx_t,t,\by)
$$

</div>

---
clicks: 0
id: continuous-dynamics-sde-l9-l10
class: theorems
---

# Continuous Dynamics & SDE (L9–L10)

<div class="block">

## Neural ODE / continuous-time NF (L9)

$$
\frac{d\bx(t)}{dt}=\bv_{\btheta}(\bx(t),t),\qquad\frac{d}{dt}\log p_t(\bx(t))=-\tr\!\left(\frac{\partial\bv_{\btheta}}{\partial\bx}\right)
$$

</div>
<div class="block">

## Forward SDE (L9–L10)

$$
d\bx=\bff(\bx,t)\,dt+g(t)\,d\bw
$$

- KFP equation; VE / VP SDEs unify NCSN and DDPM.

</div>
<div class="block">

## Reverse SDE & Probability flow ODE (L10)

$$
d\bx=\bigl[\bff(\bx,t)-g^2(t)\,\bs_{\btheta}(\bx,t)\bigr]dt+g(t)\,d\bar{\bw}
$$

$$
\frac{d\bx}{dt}=\bff(\bx,t)-\tfrac12g^2(t)\,\bs_{\btheta}(\bx,t)\quad(\text{deterministic equivalent})
$$

</div>

---
clicks: 0
id: flow-matching-l10-l11
class: theorems
---

# Flow Matching

<div class="block">

## Conditional Flow Matching

$$
\cL_{\text{CFM}}=\bbE_{t,p(\bz),p_t(\bx|\bz)}\,\bigl\|\bv_{\btheta}(\bx,t)-\bv(\bx,\bz,t)\bigr\|^2
$$

- $\nabla_{\btheta}\cL_{\text{FM}}=\nabla_{\btheta}\cL_{\text{CFM}}$: learn the marginal field using tractable conditional targets.
- Condition on an endpoint $\bz=\bx_1$ or an endpoint pair $\bz=(\bx_0,\bx_1)$.

</div>
<div class="block">

## Linear interpolation

$$
\bx_t=(1-t)\bx_0+t\bx_1
\qquad\Rightarrow\qquad
\text{training target: }\bx_1-\bx_0.
$$

Straight training paths do not imply straight sampling trajectories.

</div>
<div class="block">

## Connection to score-based diffusion

VE / VP diffusion paths are Gaussian-path choices; their probability-flow ODE velocities can be expressed through the score.

</div>

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022</a><br><a href="https://arxiv.org/abs/2209.03003">Liu X. et al. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow, 2022</a></div>

<!--
Overview bridge: the preceding slide recalls probability-flow ODEs; this slide
recalls how CFM learns a marginal velocity via conditional targets and relates
Gaussian paths back to VE/VP diffusion; the next slide changes to discrete states.
The linear-interpolation target is a sampled path derivative. Under endpoint
conditioning with an independent Gaussian source, it evaluates the conditional
field along the sampled path; under pair conditioning it is the pairwise target.
The learned marginal field averages these targets at the current state, so its
sampling trajectories need not be straight. Comparing FM and diffusion uses the
same probability path and consistent time orientation, not arbitrary objectives.
-->

---
clicks: 0
id: discrete-diffusion-l12-l13
class: theorems
---

# Discrete Diffusion

<div class="block">

## General discrete diffusion

- Transition matrices $\bQ_t$ define corruption: **uniform** replacement or **absorbing** masking.
- The forward posterior $q(\bx_{t-1}|\bx_t,\bx_0)$ is known analytically; the ELBO trains the reverse model via categorical KL terms.

</div>
<div class="block">

## Absorbing diffusion / MDLM

- Copy visible tokens and match the posterior unmasking probability: the ELBO becomes a weighted **masked-token cross-entropy**.
- **Training:** sample $\lambda\sim U(0,1)$, independently mask tokens with probability $\lambda$, and multiply their summed cross-entropies by $1/\lambda$.
- **Sampling:** start fully masked and reveal tokens in stages. Later predictions use revealed context; visible tokens stay fixed.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021</a><br><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024</a></div>

<!--
Overview bridge: after continuous dynamics, recall discrete transitions and their
categorical ELBO, then specialize to absorbing diffusion and MDLM. This completes
the family overview before the existing trilemma comparison.
The masked-CE reduction also assumes the clean-token predictor assigns zero
probability to the mask, as in the earlier absorbing reverse-model derivation.
The weight 1/lambda applies to the sum over masked positions, not an average over
their random count. Staged unmasking uses revealed context; it does not guarantee
the correct joint distribution for arbitrary parallel updates. This summary
describes the absorbing ancestral sampler, not remasking or corrective samplers.
-->

---
clicks: 0
id: generative-learning-trilemma
class: figure-slide
---

# Generative Learning Trilemma

<img class="hero" src="/figs/trilemma.png" alt="The generative learning trilemma between fast sampling, high-quality samples and mode coverage" />

A historical view of typical trade-offs, not a fundamental impossibility.

<div class="source"><a href="https://arxiv.org/abs/2112.07804">Xiao Z., Kreis K., Vahdat A. Tackling the generative learning trilemma with denoising diffusion GANs, 2021</a></div>

<!--
After the family overview, use this historical figure to introduce the three
evaluation axes: sample quality, mode coverage, and sampling cost. Its family
placements illustrate typical trade-offs at the time of the cited work; they
are not an impossibility theorem or an immutable classification. The next slide
explains how to interpret and improve those trade-offs without promising that
distillation resolves them universally. Preserve the original attributed figure.
-->

---
clicks: 0
id: generative-learning-trilemma-2
class: theorems
---

# Generative Learning Trilemma

<div class="block">

## Quality and coverage are different

Realistic samples do not guarantee that a model captures the full diversity of the data.

</div>
<div class="block">

## Sampling cost depends on the model and sampler

Both the number of sequential steps and the cost per step matter. A model family's name alone does not determine sampling speed.

</div>
<div class="block">

## The trade-off can improve

Better probability paths, sampling algorithms, and distillation can reduce sampling cost. Quality and coverage still need to be evaluated.

</div>

**Can we retain sample quality and diversity with only a few generation steps?**

<div class="source"><a href="https://arxiv.org/abs/2112.07804">Xiao Z. et al. Tackling the Generative Learning Trilemma with Denoising Diffusion GANs, 2021</a><br><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022</a><br><a href="https://arxiv.org/abs/2303.01469">Song Y. et al. Consistency Models, 2023</a></div>

<!--
Read the preceding historical triangle through its three original axes rather
than assigning fixed strengths or weaknesses to every model family. Likelihood
tractability and discrete state spaces are separate properties, not additional
vertices of this triangle. Return to consistency models and distribution matching distillation.
Ask which measurements would show whether a few-step generator preserved both
sample quality and mode coverage.
-->

---
clicks: 0
id: summary
class: summary
---

# Summary

- PF-ODE solvers (Heun, RK) floor at ${\sim}20$ steps; further acceleration requires **learning a shortcut network**.
- **Consistency Models**: a neural network $f_{\btheta}$ specified by $df_{\btheta}/dt=0$ along PF-ODE $+$ boundary $f_{\btheta}(\bx_{\epsilon},\epsilon)=\bx_{\epsilon}$; CD enforces the differential condition as a finite-difference loss on a teacher's trajectory.
- LCM extends CD to latent SD with guided distillation and skipping-step.
- **DMD**: match generator and data *distributions* via the score-difference gradient; two score networks (frozen real, online fake) in alternating optimization. DMD2 adds GAN, drops regression, adds multi-step.
- Tradeoffs: CM is more principled, DMD currently delivers the best $1$-step quality.
- Compare generative models on sample quality, mode coverage, and sampling cost. Better paths, samplers, and distillation can improve this trade-off.
