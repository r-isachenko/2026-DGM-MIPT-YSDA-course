---
theme: ../theme
layout: default
title: "Deep Generative Models — Lecture 13"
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

<div class="cover-lecture">Lecture 13</div>

Roman Isachenko

<div class="cover-institute">Moscow Institute of Physics and Technology<br>Yandex School of Data Analysis</div>

---
clicks: 0
id: recap-of-previous-lecture
class: theorems
---

# Recap of Previous Lecture

Let us choose $\bz=(\bx_0,\bx_1)$. Start with independent endpoints: $p(\bz)=p_0(\bx_0)p_1(\bx_1)$.

A **coupling** $p(\bx_0,\bx_1)$ pairs endpoints while keeping marginals $p_0$ and $p_1$.
Two-sided conditioning supports independent pairs, paired data and minibatch OT couplings.

Desired conditional endpoints:

$$
p_0(\bx|\bx_0,\bx_1)=\delta(\bx-\bx_0);\quad p_1(\bx|\bx_0,\bx_1)=\delta(\bx-\bx_1)
$$

<div class="block">

## Gaussian Conditional Probability Path

$$
\begin{aligned}
p_t(\bx|\bx_0,\bx_1)&=\cN\left(\bmu_t(\bx_0,\bx_1),\bsigma_t^2(\bx_0,\bx_1)\right);\\
\bx_t&=\bmu_t(\bx_0,\bx_1)+\bsigma_t(\bx_0,\bx_1)\odot\bepsilon
\end{aligned}
$$

</div>

Here $\bepsilon\sim\cN(\bzero,\bI)$. Positive Gaussian scales give smooth densities;
the desired Dirac endpoints require the endpoint scales to vanish.

<div class="source"><a href="https://arxiv.org/abs/2302.00482">Tong A. et al. Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport, 2023.</a><br><a href="https://dl.heeere.com/conditional-flow-matching/blog/conditional-flow-matching">A Visual Dive into Conditional Flow Matching.</a></div>

---
clicks: 0
id: recap-of-previous-lecture-2
class: theorems
---

# Recap of Previous Lecture

Straight conditional paths with constant Gaussian smoothing $\sigma>0$:

$$
\bmu_t=t\bx_1+(1-t)\bx_0,\qquad p_t^\sigma(\bx|\bx_0,\bx_1)=\cN(\bmu_t,\sigma^2\bI).
$$

Hold the sampled $\bepsilon\sim\cN(\bzero,\bI)$ fixed along the path.

$$
\bx_t=\bmu_t+\sigma\bepsilon,\qquad \bepsilon\sim\cN(\bzero,\bI).
\qquad \bv(\bx_t,\bx_0,\bx_1,t)=\bx_1-\bx_0
$$

$$
p_i^\sigma(\bx|\bx_0,\bx_1)=\cN(\bx_i,\sigma^2\bI)
\xrightarrow[\sigma\to0]{\text{weakly}}\delta(\bx-\bx_i),\qquad i\in\{0,1\}.
$$

The resulting target also applies in the deterministic limit.

<img src="/figs/linear_paths.png" alt="Straight conditional paths between paired endpoints" style="width:100%;height:230px;object-fit:contain" />

<div class="source"><a href="https://arxiv.org/abs/2302.00482">Tong A. et al. Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport, 2023.</a><br><a href="https://dl.heeere.com/conditional-flow-matching/blog/conditional-flow-matching">Image: A Visual Dive into Conditional Flow Matching.</a></div>

---
clicks: 0
id: recap-of-previous-lecture-3
class: theorems
---

# Recap of Previous Lecture

## Training Objective

$$
\bbE_{\pd(\bx(0))}\bbE_{t\sim U[0,1]}\bbE_{q(\bx(t)|\bx(0))}
\bigl\|\bs_{\btheta}(\bx(t),t)-{\color{teal}\nabla_{\bx(t)}\log q(\bx(t)|\bx(0))}\bigr\|_2^2
$$

Flow matching runs from noise to the same data point $\bx_1$, so its time $t$ corresponds to diffusion time $1-t$.

$$
p_t(\bx|\bx_1)=q_{1-t}(\bx|\bx_0=\bx_1)
$$

<div class="columns mt-4 mb-6 text-center">
<section>

## VE (NCSN)

$$
p_t(\bx|\bx_1)=\cN\left(\bx_1,\sigma_{1-t}^2\bI\right)
$$

</section>
<section>

## VP (DDPM)

$$
p_t(\bx|\bx_1)=\cN\left(\alpha_{1-t}\bx_1,\left(1-\alpha_{1-t}^2\right)\bI\right)
$$

</section>
</div>

<img src="/figs/trajectories.png" alt="Flow matching, VE and VP trajectories" style="width:100%;height:215px;object-fit:contain" />

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y., et al. Flow Matching for Generative Modeling, 2022</a></div>

---
clicks: 0
id: recap-of-previous-lecture-4
class: theorems
---

# Recap of Previous Lecture

Fix a data point $\bx_1$ and a noise draw $\bepsilon\sim\cN(\bzero,\bI)$. For $0\le t<1$,

| Gaussian path | Trajectory $\bx_t$ | Conditional velocity $\bv(\bx_t,\bx_1,t)$ |
|---|---|---|
| VE | $\bx_1+\sigma_{1-t}\bepsilon$ | $-\dfrac{\sigma'_{1-t}}{\sigma_{1-t}}(\bx_t-\bx_1)=-\sigma'_{1-t}\bepsilon$ |
| VP | $\alpha_{1-t}\bx_1+\sqrt{1-\alpha_{1-t}^2}\,\bepsilon$ | $\dfrac{\alpha'_{1-t}}{1-\alpha_{1-t}^2}(\alpha_{1-t}\bx_t-\bx_1)$ |
| Straight FM | $(1-t)\bx_0+t\bx_1,\quad \bx_0=\bepsilon$ | $\dfrac{\bx_1-\bx_t}{1-t}=\bx_1-\bx_0$ |

<div class="takeaway">

With the usual VE and VP schedules, $\bx_t$ is **nonlinear in $t$** and its velocity varies along the path.<br>
Flow matching can use either Gaussian path or a **linear interpolation** with **constant velocity** $\bx_1-\bx_0$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y., et al. Flow Matching for Generative Modeling, 2022</a></div>

---
clicks: 0
id: recap-of-previous-lecture-5
class: theorems
---

# Recap of Previous Lecture

<div class="columns">
<div class="block">

## Continuous state space

- **Discrete time** $t\in\{0,1,\ldots,T\}$ $\;\Rightarrow\;$ **DDPM / NCSN**.
- **Continuous time** $t\in[0,1]$ $\;\Rightarrow\;$ **Score-based SDE models**.

</div>
<div class="block">

## Discrete state space

- **Discrete time** $t\in\{0,1,\ldots,T\}$.
- **Continuous time** $t\in[0,1]$.

</div>
</div>
<div class="block">

## Potential advantages over left-to-right autoregressive generation

<div class="columns">
<div>

- Parallel generation
- Bidirectional context
- Flexible generation order

</div>
<div>

- Infilling and controllability
- **Iterative refinement:** revisit generated tokens when the sampler supports remasking or corrective updates.

</div>
</div>

</div>

<div class="source"><a href="https://arxiv.org/abs/2502.09992">Nie S. et al. Large language diffusion models, 2025.</a> <a href="https://arxiv.org/abs/2505.22618">Wu C. et al. Fast-dLLM, 2025.</a><br><a href="https://arxiv.org/abs/2412.10193">Schiff Y. et al. Simple guidance mechanisms for discrete diffusion models, 2025.</a> <a href="https://arxiv.org/abs/2503.00307">Wang G. et al. Remasking discrete diffusion models with inference-time scaling, 2025.</a></div>

---
clicks: 0
id: recap-of-previous-lecture-6
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Discrete Diffusion Markov Chain

We start with a single token (sequence length $m=1$) from a vocabulary of size $K$.

$$
q(\bx_t|\bx_{t-1})=\Cat(\bQ_t\bx_{t-1}).
$$

Each $\bx_t\in\{0,1\}^K$ is a **one-hot vector** encoding the categorical state.

</div>
<div class="block">

## Transition Matrix

$$
[\bQ_t]_{ij}=q(x_t=i|x_{t-1}=j),\qquad\sum_{i=1}^K[\bQ_t]_{ij}=1.
$$

$$
q(\bx_t|\bx_0)=\Cat(\bQ_{1:t}\bx_0),\qquad\bQ_{1:t}=\bQ_t\bQ_{t-1}\cdots\bQ_1.
$$

</div>

- The choice of $\bQ_t$ determines how information is erased and what the stationary distribution becomes.
- $\bQ_t$ and $\bQ_{1:t}$ should be easy to compute for each $t$.

**Uniform diffusion.** With probability $\beta_t$, draw a symbol uniformly ($\bU_{ij}=1/K$).

**Absorbing diffusion.** With probability $\beta_t$, replace the token by the mask $m$.

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 0
id: recap-of-previous-lecture-7
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Uniform vs. Absorbing Transition Matrix

Here $\bar\alpha_t=\prod_{s=1}^t(1-\beta_s)$ is the probability of no replacement in the first $t$ steps.

| Aspect | Uniform Diffusion | Absorbing Diffusion |
|---|---|---|
| $\bQ_t$ | $(1-\beta_t)\bI+\beta_t\bU$ | $(1-\beta_t)\bI+\beta_t\be_m\bone^\top$ |
| $\bQ_{1:t}$ | $\bar\alpha_t\bI+(1-\bar\alpha_t)\bU$ | $\bar\alpha_t\bI+(1-\bar\alpha_t)\be_m\bone^\top$ |
| $\bQ_{1:\infty}$, $\bar\alpha_t\to0$ | $\bU$ | $\be_m\bone^\top$ |
| Limiting token distribution | $\Cat(\bone/K)$, all $K$ tokens equally likely | $\Cat(\be_m)$, mask $m$ with probability $1$ |
| Interpretation | Random replacement | Gradual masking of tokens |
| Application | Image diffusion | Text diffusion $\approx$ Masked LM |

</div>
<div class="block">

Both schemes gradually destroy information, but differ in their stationary limit. Absorbing diffusion bridges diffusion and masked-language-model objectives.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 0
id: recap-of-previous-lecture-8
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Discrete conditioned reverse distribution

$$
q(\bx_{t-1}|\bx_t,\bx_0)=\Cat\left(\frac{\bQ_t^\top\bx_t\odot\bQ_{1:t-1}\bx_0}{\bx_t^\top\bQ_{1:t}\bx_0}\right).
$$

</div>
<div class="block">

## ELBO term

$$
\cL_t=\bbE_{q(\bx_t|\bx_0)}\KL\bigl(q(\bx_{t-1}|\bx_t,\bx_0)\,\|\,\pt(\bx_{t-1}|\bx_t)\bigr).
$$

</div>

The reverse process $\pt(\bx_{t-1}|\bx_t)$ is a learned categorical distribution:

$$
\pt(\bx_{t-1}|\bx_t)=\Cat\bigl(\bpi_{\btheta}(\bx_t,t)\bigr),
$$

where $\bpi_{\btheta}$ is a neural network.

$$
\cL_t=\bbE_{q(\bx_t|\bx_0)}\Ent\Bigl(q(\bx_{t-1}|\bx_t,\bx_0),\,\pt(\bx_{t-1}|\bx_t)\Bigr)+\text{const},
\qquad t=2,\ldots,T.
$$

<div class="takeaway">

In discrete diffusion, $\cL_t$ is the **expected cross-entropy** between the forward posterior and the reverse model's prediction for the token at step $t-1$, plus a constant independent of $\btheta$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 0
id: outline
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br>Continuous Time Formulation<br>Block Diffusion</div></div></div>

</div>

---
clicks: 0
id: outline-2
section: "Discrete Diffusion"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br>Continuous Time Formulation<br>Block Diffusion</div></div></div>

</div>

---
clicks: 0
id: outline-7
section: "From Token to Sequence"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub"><strong>From Token to Sequence</strong><br>Absorbing Diffusion<br>Continuous Time Formulation<br>Block Diffusion</div></div></div>

</div>

---
clicks: 2
id: from-token-to-sequence
class: theorems
---

# From Token to Sequence

<div class="block">

## One-hot sequence representation

$$
\bX_t=[\bx_t^1,\ldots,\bx_t^m]\in\{0,1\}^{K\times m},\qquad \bone^\top\bx_t^i=1.
$$

- Column $\bx_t^i$ is the one-hot vector for the token at position $i$ in a sequence of length $m$.
- The matrix $\bX_t$ is only notation. In practice, we store one integer token ID per position.

</div>
<div class="block" v-click="1">

## Independent Token-wise Forward Process

We assume that tokens take independent Markov steps given $\bX_{t-1}$ and that all positions share $\bQ_t$.

$$
q(\bX_t|\bX_{t-1})
=\prod_{i=1}^m q(\bx_t^i|\bx_{t-1}^i)
=\prod_{i=1}^m \Cat(\bQ_t\bx_{t-1}^i)
=\Cat(\bQ_t\bX_{t-1}).
$$

</div>
<div class="block" v-click="2">

## Continuous Diffusion Analogy

- Gaussian DDPMs with diagonal covariance add noise independently to each pixel.
- The reverse model learns dependencies across pixels.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 3
id: from-token-to-sequence-2
class: theorems
---

# From Token to Sequence

<div class="block">

## Forward Transitions

$$
q(\bX_t|\bX_{t-1})=\prod_{i=1}^m q(\bx_t^i|\bx_{t-1}^i)=\Cat(\bQ_t\bX_{t-1})
$$

<div v-click="1">

$$
q(\bX_t|\bX_0)=\Cat(\bQ_{1:t}\bX_0)
$$

</div>
</div>
<div class="block" v-click="2">

## Conditioned Reverse Distribution

$$
q(\bx_{t-1}|\bx_t,\bx_0)=\Cat\left(\frac{\bQ_t^\top\bx_t\odot\bQ_{1:t-1}\bx_0}{\bx_t^\top\bQ_{1:t}\bx_0}\right).
$$

$$
q(\bX_{t-1}|\bX_t,\bX_0)=\prod_{i=1}^m q(\bx_{t-1}^i|\bx_t^i,\bx_0^i).
$$

The token chains are independent given $\bX_0$, so Bayes’ rule gives this product (proof omitted).

</div>
<div v-click="3">

- Both $q(\bX_t|\bX_0)$ and $q(\bX_{t-1}|\bX_t,\bX_0)$ factorize over positions.
- The reverse model can condition each prediction on the entire noisy sequence $\bX_t$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 1
id: reverse-model-for-sequence
class: theorems
---

# Reverse Model for Sequence

$$
\pt(\bX_{t-1}|\bX_t)=\prod_{i=1}^m\pt(\bx_{t-1}^i|{\color{#8854c0}\bX_t}).
$$

- The output factorizes (parallel prediction across positions).
- Each factor $\pt(\bx_{t-1}^i|{\color{#8854c0}\bX_t})$ conditions on the entire noisy sequence ${\color{#8854c0}\bX_t}$.

<div class="block" v-click="1">

## Objective: $\cL_t$ term

$$
\begin{aligned}
&\KL\left(q(\bX_{t-1}|\bX_t,\bX_0)\,\|\,\pt(\bX_{t-1}|\bX_t)\right)\\
&=\sum_{i=1}^m\KL\left(q(\bx_{t-1}^i|\bx_t^i,\bx_0^i)\|\pt(\bx_{t-1}^i|\bX_t)\right).
\end{aligned}
$$

Each term compares two distributions for the token at step $t-1$. How does it simplify when the forward process only masks tokens?

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

---
clicks: 0
id: outline-3
section: "Absorbing Diffusion"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br><strong>Absorbing Diffusion</strong><br>Continuous Time Formulation<br>Block Diffusion</div></div></div>

</div>

---
clicks: 0
id: generative-models-taxonomy
---

# Generative Models Taxonomy

<TaxonomyDiagram class="taxonomy" absorbing-diffusion />

---
clicks: 3
id: absorbing-diffusion-forward-process
class: theorems
---

# Absorbing Diffusion: Forward Process

Let's restrict to the case of absorbing transition matrix.

$$
\begin{aligned}
\bQ_t&=(1-\beta_t)\bI+\beta_t\be_m\bone^\top,\qquad\bar\alpha_t=\prod_{s=1}^t(1-\beta_s),\\
\bQ_{1:t}&=\bar\alpha_t\bI+(1-\bar\alpha_t)\be_m\bone^\top.
\end{aligned}
$$

<div v-click="1">

Each position is either still clean or already masked:

$$
q(\bx_t|\bx_0)=\bar\alpha_t[\bx_t=\bx_0]+(1-\bar\alpha_t)[\bx_t=\be_m]
$$

</div>
<div v-click="2">

$$
\bQ_t=\begin{pmatrix}
1-\beta_t&0&{\color{#8854c0}0}\\
0&1-\beta_t&{\color{#8854c0}0}\\
\beta_t&\beta_t&{\color{#8854c0}1}
\end{pmatrix}
\quad\Rightarrow\quad\text{the masked state is absorbing.}
$$

</div>
<div class="block" v-click="3">

## Conditioned reverse distribution

$$
q(\bx_{t-1}|\bx_t,\bx_0)=\Cat\left(\frac{\bQ_t^\top\bx_t\odot\bQ_{1:t-1}\bx_0}{\bx_t^\top\bQ_{1:t}\bx_0}\right).
$$

How does this distribution simplify for the absorbing transition matrix?

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin et al. Structured denoising diffusion models, 2021.</a> <a href="https://arxiv.org/abs/2406.07524">Sahoo et al. Simple and effective masked diffusion language models, 2024.</a></div>

---
clicks: 2
id: absorbing-diffusion
class: theorems
---

# Absorbing Diffusion

<div class="block">

## One forward trajectory from a clean token

$$
{\color{#007f82}\bx_0 \;\longrightarrow\; \bx_0 \;\longrightarrow\; \bx_0}
\;\xrightarrow{\text{first mask}}\;
{\color{#8854c0}\be_m \;\longrightarrow\; \be_m \;\longrightarrow\; \be_m}
$$

</div>
<div class="block" v-click="1">

## One step backward $\;(\bx_{t-1}\leftarrow\bx_t)$

$$
\underbrace{{\color{#007f82}\bx_0} \xleftarrow{\;1\;} {\color{#007f82}\bx_0}}_{\text{clean at }t}
\qquad\qquad
\underbrace{
  {\color{#007f82}\bx_0} \xleftarrow{\;\rho_t\;} {\color{#8854c0}\be_m}
  \quad\text{or}\quad
  {\color{#8854c0}\be_m} \xleftarrow{\;1-\rho_t\;} {\color{#8854c0}\be_m}
}_{\text{masked at }t}
$$

At $t-1$, a fraction $\bar\alpha_{t-1}$ of tokens are still clean. Step $t$ masks a fraction $\beta_t$ of them.

Given $\bx_t=\be_m$, the probability that the first mask occurred at step $t$ is

$$
\rho_t
=\frac{\bbP(\text{first masked at }t)}{\bbP(\text{masked by }t)}
=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t}.
$$

</div>
<div class="block" v-click="2">

## Conditioned reverse distribution

$$
q(\bx_{t-1}|\bx_t,\bx_0)
=\Cat\bigl(\rho_t\,\bx_0+(1-\rho_t)\,\bx_t\bigr).
$$

If $\bx_t=\bx_0$, both weights go to $\bx_0$, so $q(\bx_{t-1}=\bx_0\mid\bx_t,\bx_0)=\rho_t+(1-\rho_t)=1$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 2
id: absorbing-diffusion-2
class: theorems
---

# Absorbing Diffusion

<div class="block">

## Sequence Distribution

$$
q(\bX_{t-1}|\bX_t,\bX_0)=\prod_{i=1}^m q(\bx_{t-1}^i|\bx_t^i,\bx_0^i).
$$

</div>

The forward process produces **random partial observations** of the clean sequence.

$$
\bx_t^i\ne\be_m\;\Rightarrow\;\bx_{t-1}^i=\bx_t^i,\qquad
\bx_t^i=\be_m\;\Rightarrow\;\bx_{t-1}^i\in\{\bx_0^i,\be_m\}.
$$

<div v-click="1">

At a visible position, the forward posterior puts probability $1$ on $\bx_t^i$. If the reverse model copies this token, the two distributions coincide.

$$
q(\bx_{t-1}^i|\bx_t^i,\bx_0^i)
=\pt(\bx_{t-1}^i|\bX_t)
=[\bx_{t-1}^i=\bx_t^i]
\quad\Longrightarrow\quad
\KL(q\|\pt)=\log\frac{1}{1}=0.
$$

</div>
<div class="takeaway" v-click="2">

Only **masked positions** contribute to the training loss.

$$
\cL_t=\bbE_{q(\bX_t|\bX_0)}\!\left[
\sum_{i:\,\bx_t^i=\be_m}
\KL\bigl(q(\bx_{t-1}^i|\bx_t^i,\bx_0^i)\,\|\,\pt(\bx_{t-1}^i|\bX_t)\bigr)
\right].
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 1
id: reverse-model-for-sequence-2
class: theorems
---

# From Masked-Position KL to Cross-Entropy

At a masked position $\bx_t^i=\be_m$, the reverse model unmasks with the posterior probability $\rho_t$.
The network uses the entire noisy sequence $\bX_t$ to predict a distribution over non-mask tokens.

$$
\pt(\bx_{t-1}^i=\bv\mid\bX_t)
=\rho_t\,\pt(\bx_0^i=\bv\mid\bX_t),\qquad \bv\ne\be_m.
$$

## What does this position contribute to the loss?

<div v-click="1">

Both distributions assign probability $1-\rho_t$ to the mask. The forward posterior puts its remaining mass $\rho_t$ on the original token $\bx_0^i$.

$$
\begin{aligned}
\KL\bigl(q(\bx_{t-1}^i|\bx_t^i,\bx_0^i)\,\|\,\pt(\bx_{t-1}^i|\bX_t)\bigr)
&=\underbrace{(1-\rho_t)\log 1}_{\text{still masked}}
+\underbrace{\rho_t\log\frac{\rho_t}{\rho_t\,\pt(\bx_0^i|\bX_t)}}_{\text{original token}}\\
&=-\rho_t\log\pt(\bx_0^i|\bX_t).
\end{aligned}
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 2
id: absorbing-diffusion-3
class: theorems
---

# From One Masked Position to the Sequence Loss

<div class="columns balanced">
<div>

<img src="/figs/abs_diff.png" alt="A red outline marks one corrupted sequence. Its white positions are masked, and the top row contains their original tokens." style="width:100%;height:240px;object-fit:contain" />

</div>
<div>

## How do we score the highlighted sequence?

The red outline marks one corrupted sequence $\bX_t$. For each white (masked) position, the target is the token in the same column of the clean top row $\bX_0$.

<div v-click="1">

$$
\sum_{i:\,\bx_t^i=\be_m}
\bigl[-\rho_t\log\pt(\bx_0^i|\bX_t)\bigr].
$$

</div>
</div>
</div>
<div class="block" v-click="2">

## Masked-token loss from the ELBO

For fixed $\bX_0$ and $t$, average the loss over corrupted sequences $\bX_t$.

$$
\cL_t=\bbE_{q(\bX_t|\bX_0)}\!\left[
\rho_t\sum_{i=1}^m[\bx_t^i=\be_m]\,\big[-\log\pt(\bx_0^i|\bX_t)\big]
\right].
$$

Training estimates this expectation with one draw of $\bX_t$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin et al. Structured denoising diffusion models, 2021, Appendix A.3.</a> <a href="https://arxiv.org/abs/2406.07524">Sahoo et al. Simple and effective masked diffusion language models, 2024.</a></div>

<!--
An auxiliary loss on all original tokens replaces $\rho_t[\bx_t^i=\be_m]$ by $1$.
-->

---
clicks: 0
id: algorithm-discrete-time-absorbing-diffusion
class: theorems
---

# Algorithm: Discrete-Time Absorbing Diffusion

<div class="block">

## Training

<ol>

<li>

Sample $\bX_0\sim\pd(\bX)$, $t\sim U\{1,\ldots,T\}$.

</li>

<li>

Sample the corrupted sequence by independent masking:

$$
\bx_t^i=\begin{cases}
\be_m,&\text{with prob. }1-\bar\alpha_t,\\
\bx_0^i,&\text{with prob. }\bar\alpha_t,
\end{cases}\qquad i=1,\dots,m.
$$

</li>

<li>

Predict logits $\ell_{ki}$ for each non-mask token $k$ at every position $i$ in one pass (include $t$ if time-conditioned).

$$
(\bX_t,t)
\xrightarrow{\NN_{\btheta}}
[\ell_{ki}]
\xrightarrow{\text{column-wise }\softmax}
\bP\in[0,1]^{(K-1)\times m}.
$$

$$
P_{ki}=\pt(\bx_0^i=\be_k\mid\bX_t),\qquad
\pt(\bX_0|\bX_t)=\prod_{i=1}^m\pt(\bx_0^i|\bX_t).
$$

</li>

<li>

Compute the weighted cross-entropy at masked positions, using the original token $\bx_0^i$ as the target.

$$
\cL=\rho_t\sum_{i=1}^m[\bx_t^i=\be_m]\,\big[-\log\pt(\bx_0^i|\bX_t)\big].
$$

</li>

</ol>

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 0
id: algorithm-discrete-time-absorbing-diffusion-2
class: theorems
---

# Algorithm: Discrete-Time Absorbing Diffusion

<div class="block">

## Sampling

<ol>

<li>

Initialize $\bX_T\leftarrow\be_m\bone^\top$ (fully masked).

</li>

<li>

Iterate for $t=T,T-1,\ldots,1$:

<ol>

<li>

Predict $\pt(\bx_0^i|\bX_t)$ for all positions.

</li>

<li>

For each masked position ($\bx_t^i=\be_m$):

$$
\bx_{t-1}^i=\begin{cases}
\hat{\bx}_0^i\sim\pt(\bx_0^i|\bX_t),&\text{with prob. }\rho_t,\\
\be_m,&\text{with prob. }1-\rho_t.
\end{cases}
$$

</li>

<li>

For each unmasked position: $\bx_{t-1}^i=\bx_t^i$.

</li>

</ol>

</li>

<li>

Return the final sequence $\bX_0$ (fully unmasked).

</li>

</ol>

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 3
id: why-unmask-in-several-steps
class: theorems
---

# Why Unmask in Several Steps?

Suppose the data contain only two sequences: $\pd(AA)=\pd(BB)=\tfrac12$.

<div v-click="1">

From <code>[MASK, MASK]</code>, even a perfect predictor assigns probability $\tfrac12$ to $A$ and $B$ at each position.

</div>
<div v-click="2">

## Unmask both positions independently

| Sequence | $AA$ | $AB$ | $BA$ | $BB$ |
|---|---|---|---|---|
| Data | $1/2$ | $0$ | $0$ | $1/2$ |
| One-step sampling | $1/4$ | $1/4$ | $1/4$ | $1/4$ |

**Half the samples are invalid:** correct token marginals do not specify their joint distribution.

</div>
<div class="block" v-click="3">

## Reveal a token, then predict again

<code>[MASK, MASK]</code> → <code>[A, MASK]</code> → <code>[A, A]</code>.
Given the first $A$, the perfect predictor assigns probability $1$ to the second $A$.

Later steps condition on revealed tokens, allowing dependent choices.
The absorbing sampler keeps revealed tokens fixed.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Factorized reverse process and sampling: Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024.</a></div>

---
clicks: 0
id: outline-4
section: "Continuous Time Formulation"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br><strong>Continuous Time Formulation</strong><br>Block Diffusion</div></div></div>

</div>

---
clicks: 3
id: from-discrete-time-to-mask-rate
class: theorems
---

# From Discrete Time to Mask Rate

In absorbing diffusion, the forward process is

$$
q(\bx_t|\bx_0)=\bar\alpha_t[\bx_t=\bx_0]+(1-\bar\alpha_t)[\bx_t=\be_m].
$$

<div v-click="1">

- The distribution depends on $t$ only through the scalar

$$
\lambda_t=1-\bar\alpha_t\in[0,1].
$$

</div>
<div v-click="2">

- We can therefore reparameterize the corruption level by

$$
t\quad\Rightarrow\quad\lambda\in[0,1].
$$

</div>
<div v-click="3">

- We directly define a family of corrupted distributions indexed by a continuous mask rate $\lambda$:

$$
q(\bx_\lambda|\bx_0)=(1-\lambda)[\bx_\lambda=\bx_0]+\lambda[\bx_\lambda=\be_m].
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 2
id: discrete-elbo-revisited
class: theorems
---

# Discrete ELBO Revisited

With $\lambda_t=1-\bar\alpha_t$, let $\Delta\lambda_t=\lambda_t-\lambda_{t-1}$. The per-step weight is

$$
\rho_t=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t}
=\frac{\bar\alpha_{t-1}-\bar\alpha_t}{1-\bar\alpha_t}
={\color{#8854c0}\frac{\Delta\lambda_t}{\lambda_t}}.
$$

<div v-click="1">

Sum the per-step losses and refine the mask-rate grid: $\Delta\lambda_t$ becomes $d\lambda$.

$$
\cL=\int_0^1{\color{#8854c0}\frac{1}{\lambda}}\bbE_{q_\lambda(\bX_\lambda|\bX_0)}\sum_{i=1}^m[\bx_\lambda^i=\be_m]\left[-\log\pt(\bx_0^i|\bX_\lambda)\right]d\lambda.
$$

</div>
<div class="block" v-click="2">

## The ELBO fixes the weight

For $\lambda\sim U(0,1)$, multiply the **sum of masked-token cross-entropies** by $1/\lambda$.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

<!--
Keep this bridge brief (about one minute): the finite-step identity gives
rho_t = Delta lambda_t / lambda_t; summing the weighted masked-CE terms gives
a Riemann sum, hence the continuous weight 1/lambda. Do not introduce a new
auxiliary loss symbol or a separate derivation slide.

The displayed objective is the model-dependent negative-ELBO objective, averaged
over clean data during training. It uses the existing reverse parameterization:
copy visible tokens, match the posterior unmasking probability, and assign zero
clean-token probability to the mask. Take lambda_0=0 and lambda_T=1; the first
step contains reconstruction (rho_1=1), and the fully masked prior is fixed.
The continuum limit refines the mask-rate grid, with the usual integrability
conditions. At lambda=0 interpret the integral as a limit; sample lambda>0.
For finite conditional CE, the probability lambda that a position is masked
compensates the 1/lambda factor in the expectation, not in each sampled loss.
The sum of masked-token CEs must not silently become an average over the random
number of masked positions. Averaging over the fixed sequence length is only
a constant rescaling. In discrete-time Training, uniform t estimates the sum
up to the constant factor T, which is omitted there as a loss-scale convention.
These details are speaker notes, not additional material to explain in class.
-->

---
clicks: 0
id: algorithm-masked-diffusion-language-model-mdlm
class: theorems
---

# Algorithm: Masked Diffusion Language Model (MDLM)

<div class="block">

## Training

<ol>

<li>

Sample $\bX_0\sim\pd(\bX)$, ${\color{#8854c0}\lambda\sim U(0,1)}$.

</li>

<li>

Sample the corrupted sequence by independent masking:

$$
\bx_{{\color{#8854c0}\lambda}}^i=\begin{cases}
\be_m,&\text{with prob. }{\color{#8854c0}\lambda},\\
\bx_0^i,&\text{with prob. }{\color{#8854c0}1-\lambda},
\end{cases}\qquad i=1,\dots,m.
$$

</li>

<li>

Predict token distributions in parallel:

$$
\pt(\bX_0|\bX_{{\color{#8854c0}\lambda}})=\prod_{i=1}^m\pt(\bx_0^i|\bX_{{\color{#8854c0}\lambda}}).
$$

</li>

<li>

Compute masked-CE loss:

$$
\cL={\color{#8854c0}\frac{1}{\lambda}}\sum_{i=1}^m[\bx_{{\color{#8854c0}\lambda}}^i=\be_m]\,\big[-\log\pt(\bx_0^i|\bX_{{\color{#8854c0}\lambda}})\big].
$$

</li>

</ol>

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 0
id: algorithm-masked-diffusion-language-model-mdlm-2
class: theorems
---

# Algorithm: Masked Diffusion Language Model (MDLM)

<div class="block">

## Sampling

<ol>

<li>

Initialize $\bX_{{\color{#8854c0}\lambda_1}}\leftarrow\be_m\bone^\top$ (fully masked).

</li>

<li>

Iterate for $\ell=1,\ldots,L-1$ over a decreasing schedule ${\color{#8854c0}1=\lambda_1>\lambda_2>\cdots>\lambda_L=0}$:

<ol>

<li>

Predict $\pt(\bx_0^i|\bX_{{\color{#8854c0}\lambda_\ell}})$ for all positions.

</li>

<li>

For each masked position ($\bx_{{\color{#8854c0}\lambda_\ell}}^i=\be_m$):

$$
\bx_{{\color{#8854c0}\lambda_{\ell+1}}}^i=\begin{cases}
\hat{\bx}_0^i\sim\pt(\bx_0^i|\bX_{{\color{#8854c0}\lambda_\ell}}),&\text{with prob. }{\color{#8854c0}1-\tfrac{\lambda_{\ell+1}}{\lambda_\ell}},\\
\be_m,&\text{with prob. }{\color{#8854c0}\tfrac{\lambda_{\ell+1}}{\lambda_\ell}}.
\end{cases}
$$

</li>

<li>

For each unmasked position: $\bx_{{\color{#8854c0}\lambda_{\ell+1}}}^i=\bx_{{\color{#8854c0}\lambda_\ell}}^i$.

</li>

</ol>

</li>

<li>

Return the final sequence $\bX_{{\color{#8854c0}\lambda_L}}$ (fully unmasked).

</li>

</ol>

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 0
id: algorithm-masked-diffusion-language-model-mdlm-3
class: theorems
---

# Algorithm: Masked Diffusion Language Model (MDLM)

**Note:** Once unmasked, a token stays unmasked. So for a currently masked token:

$$
\bbP(\bx_{\lambda_{\ell+1}}^i=\be_m\mid\bx_{\lambda_\ell}^i=\be_m)=\frac{\lambda_{\ell+1}}{\lambda_\ell}.
$$

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

---
clicks: 3
id: masked-diffusion-and-any-order-autoregression
class: theorems
---

# Masked Diffusion and Any-Order Autoregression

Reveal one token at a time, conditioning on all visible tokens.

<div v-click="1">

<code>[M, M, M]</code> → <code>[M, A, M]</code> → <code>[M, A, B]</code> → <code>[C, A, B]</code>

Here <code>M</code> denotes a mask. The generation order is **2 → 3 → 1**.

This is **autoregressive generation in the chosen order**.

</div>
<div class="block" v-click="2">

## A connection between training objectives

With independent masking and a **time-independent predictor**, the continuous masked-diffusion objective equals the average autoregressive loss over **uniformly random token orders**.

The predictor uses visible tokens and their positions, without a separate time input.

</div>
<div v-click="3">

Unmasking several tokens independently in one step is a different sampling procedure.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.03736">Ou J. et al. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data, 2024</a></div>

<!--
Narrative: the preceding MDLM Sampling fixes revealed tokens; this slide considers
one-token updates, reconnects them to autoregressive generation, and states the
objective equivalence. Next, fix the left-to-right order of whole blocks and
allow parallel predictions within each block. The letters illustrate a possible
sample, not an assumed data distribution. Token positions stay fixed; only the
order of revealing changes.

No proof in the presentation. The equality uses the already introduced objective:
independent, token-independent masking at rate lambda over the full interval
(0,1), weight 1/lambda, and a sum of masked-token cross-entropies. Use the same
clean-token predictor without explicit time conditioning in both objectives.
The AR objective averages the sum of negative log conditionals over uniformly
random permutations, each conditional evaluated on the previously revealed
tokens and their original positions. It is an average of order-specific NLLs,
not the negative log of the average order-specific probability. Learned
conditionals need not define the same joint distribution for every order.
Time independence describes the clean-token predictor, not the schedule-dependent
unmasking probability or a general discrete score. The result does not identify
arbitrary parallel, confidence-based, or remasking samplers with serial AR.
MaskGIT and practical samplers are reserved for the separately agreed discussion.
-->

---
clicks: 0
id: outline-block-diffusion
section: "Block Diffusion"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br>Continuous Time Formulation<br><strong>Block Diffusion</strong></div></div></div>

</div>

---
clicks: 2
id: autoregression-over-blocks
class: theorems
---

# Autoregression over Blocks

Can we keep extending a sequence while predicting several tokens in parallel?

<div v-click="1">

Split the $m$ tokens into $B$ consecutive blocks of size $s$. For block $I_b$, the clean prefix is $\bX_0^{<b}$.

$$
\pt(\bX_0)=\prod_{b=1}^{B}
\underbrace{\pt\bigl(\bX_0^{I_b}\mid\bX_0^{<b}\bigr)}_{\text{masked diffusion within block }b}
$$

</div>
<div v-click="2">

<img src="/figs/block-factorization.svg" alt="The same six words grouped into six one-token blocks, two three-token blocks, or one full-sequence block." style="display:block;width:100%;max-width:1060px;margin:12px auto" />

Each box is one factor. At $s=1$ we recover token autoregression. At $s=m$ we recover full-sequence MDLM.

One BD3-LM run on OpenWebText used $B=m/s=64$ blocks of $s=16$ tokens per window ($m=1024$).

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models, 2025.</a></div>

<!--
Use the middle row to connect the formula to the next slide. When the target
block is “New York City”, which words can the denoiser already see?
Each word is one illustrative token. An outline groups one conditional
distribution, which can take several denoising steps to sample.
-->

---
clicks: 1
id: masked-block-diffusion-training
class: theorems
---

# Training a Masked Block Diffusion Model

| Clean prefix | Noisy block | Prediction targets |
|---|---|---|
| <code>We flew to</code> | <code>[M] York [M]</code> | <code>New</code> and <code>City</code> |

<div class="block" v-click="1">

## Training

1. Sample $\bX_0\sim\pd(\bX)$, then draw independent mask rates $\lambda_b\sim U(0,1)$ for all blocks.
2. Mask tokens in $I_b$ independently at rate $\lambda_b$. With $s=16$ and $\lambda_b=0.5$, expect 8 masks.
3. Predict the masked tokens from the noisy block and clean prefix. Compute their weighted cross-entropy.

$$
\cL=\sum_{b=1}^{B}\frac{1}{\lambda_b}\sum_{i\in I_b}
[\bx_{\lambda_b}^i=\be_m]\,
\Bigl[-\log\pt\Bigl(\bx_0^i\mid
\underbrace{\bX_0^{<b}}_{\text{clean prefix}},
\underbrace{\bX_{\lambda_b}^{I_b}}_{\text{noisy block}}
\Bigr)\Bigr].
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion, 2025, Eq. (8).</a> <a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024.</a></div>

<!--
In this training example, “New” can use “York” on its right and “We flew to”
on its left. Both masked positions contribute to the sum. Each term uses
the clean prefix from the data, even when training on many blocks in parallel.
Future blocks and the clean version of the target block are hidden from its
denoiser. The formula is one sampled training loss for uniform mask rates.
-->

---
clicks: 3
id: masked-block-diffusion-sampling
class: theorems
---

# Sampling One Block at a Time

<div class="block">

## Sampling

1. Initialize the prefix with the prompt. Fill the next block with $s$ masks.
2. Denoise with MDLM given the prefix. Predict masked tokens in parallel and copy visible tokens.
3. Append the completed block and repeat. Stop at the end-of-sequence token or the length limit.

</div>

<div class="block-sampling-trace">
  <img src="/figs/block-sampling.svg" style="clip-path:inset(0 0 71% 0)" alt="The fixed prompt is We flew to. The second block starts with three masks." />
  <img v-click="1" src="/figs/block-sampling.svg" style="clip-path:inset(29% 0 53% 0)" alt="The first denoising step reveals York in the middle of the second block." />
  <img v-click="2" src="/figs/block-sampling.svg" style="clip-path:inset(47% 0 35% 0)" alt="The next step reveals New and City together, completing New York City." />
  <img v-click="3" src="/figs/block-sampling.svg" style="clip-path:inset(65% 0 0 0)" alt="New York City joins the fixed prefix. The third block starts with three masks." />
</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion, 2025, Algorithm 2.</a></div>

<style scoped>
.block-sampling-trace { display: grid; max-width: 1060px; margin: 12px auto 0; }
.block-sampling-trace img { grid-area: 1 / 1; width: 100%; }
</style>

<!--
“New” and “City” are sampled on the same update. Both predictions use
the preceding state, [M] York [M]. In the last row, the next block can use
all six words in “We flew to New York City” as its prefix.
-->

---
clicks: 0
id: summary
class: summary
---

# Summary

- For sequences, the forward process factorizes over tokens. The reverse model uses the whole corrupted sequence to predict the tokens at step $t-1$ in parallel.
- With a reverse model that copies visible tokens and matches the unmasking probability, the absorbing ELBO weights the cross-entropy for each masked position's original token by $\rho_t$.
- MDLM reveals tokens in stages to capture dependencies that independent one-step sampling can miss even with correct marginals. Masked block diffusion generates blocks from left to right and uses the completed prefix at every denoising step.
- With independent masking and a time-independent predictor, the continuous masked-diffusion objective equals the average AR loss over uniformly random token orders.
