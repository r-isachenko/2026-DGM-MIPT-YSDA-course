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

On a step from $\lambda$ to $\lambda'<\lambda$, the absorbing sampler reveals each mask with probability $1-\lambda'/\lambda$. LLaDA uses confidence to choose which positions to fill next.

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024, Secs. 3.3–3.5.</a> <a href="https://arxiv.org/abs/2406.03736">Ou J. et al. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data, 2024, Secs. 3.1, 3.3.</a> <a href="https://arxiv.org/abs/2502.09992">Nie S. et al. Large Language Diffusion Models, 2025, Sec. 2.4 and Appendix B.4, Table 9.</a></div>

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

</div>
<div class="block">

## Sampling

1. Place $s$ masks after the prompt. For $t=T,\ldots,1$, predict in parallel from the prefix and noisy block.
2. Fill masks independently with probability $\rho_t$. Draw tokens from their predictions. Copy visible tokens.
3. Append the completed block to the prefix. Repeat until the end-of-sequence token or the length limit.

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1605.08803">Dinh L. et al. Density Estimation Using Real NVP, 2016.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1312.6114">Kingma D. P. and Welling M. Auto-Encoding Variational Bayes, 2013.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A. et al. Neural Discrete Representation Learning, 2017.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1406.2661">Goodfellow I. et al. Generative Adversarial Nets, 2014.</a> · <a href="https://arxiv.org/abs/1701.07875">Arjovsky M. et al. Wasserstein GAN, 2017.</a><br><a href="https://arxiv.org/abs/1904.06991">Kynkäänniemi T. et al. Improved Precision and Recall Metric for Assessing Generative Models, 2019.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1907.05600">Song Y. and Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019.</a> · <a href="https://yang-song.net/blog/2021/score/">Figure from Song Y., score-model tutorial, 2021.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/2006.11239">Ho J. et al. Denoising Diffusion Probabilistic Models, 2020.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/2010.02502">Song J. et al. Denoising Diffusion Implicit Models, 2020.</a> · <a href="https://arxiv.org/abs/2207.12598">Ho J. and Salimans T. Classifier-Free Diffusion Guidance, 2022.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1806.07366">Chen R. T. Q. et al. Neural Ordinary Differential Equations, 2018.</a> · <a href="https://arxiv.org/abs/1810.01367">Grathwohl W. et al. FFJORD, 2018.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/2011.13456">Song Y. et al. Score-Based Generative Modeling through Stochastic Differential Equations, 2020.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022.</a> · <a href="https://arxiv.org/abs/2209.03003">Liu X. et al. Flow Straight and Fast, 2022.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured Denoising Diffusion Models in Discrete State-Spaces, 2021.</a> · <a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/1711.00937">VQ-VAE example from van den Oord A. et al. Neural Discrete Representation Learning, 2017.</a></div>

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

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025.</a></div>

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
- A model can represent a high-dimensional distribution by learning how to draw a sample. Block diffusion generates blocks in order and denoises the tokens within each block.
