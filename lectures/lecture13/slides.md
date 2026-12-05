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
Two-sided conditioning supports independent pairs, paired data and minibatch OT couplings. The coupling changes pair sampling while preserving the interpolation and velocity target.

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

<script setup>
import ConditioningDemo from '../lecture12/components/ConditioningDemo.vue'
</script>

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

<ConditioningDemo static-view />

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y. et al. Flow Matching for Generative Modeling, 2022.</a><br><a href="https://arxiv.org/abs/2302.00482">Tong A. et al. Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport, 2023.</a></div>

---
clicks: 0
id: recap-of-previous-lecture-3
class: theorems
---

<div class="columns balanced" style="grid-template-columns: 1.8fr 1fr">
<section>

# Recap of Previous Lecture

## Flow Matching vs Score-Based SDE Models

$$
\bbE_{\pd(\bx(0))}\bbE_{t\sim U[0,1]}\bbE_{q(\bx(t)|\bx(0))}
\bigl\|\bs_{\btheta}(\bx(t),t)-{\color{teal}\nabla_{\bx(t)}\log q(\bx(t)|\bx(0))}\bigr\|_2^2
$$

Flow matching time $t$ corresponds to diffusion time $1-t$, so $p_t(\bx|\bx_1)=q_{1-t}(\bx|\bx_0=\bx_1)$.

Fix a data point $\bx_1$ and a noise draw $\bepsilon\sim\cN(\bzero,\bI)$. For $0\le t<1$,

</section>
<img src="/figs/trajectories.png" alt="Flow matching, VE and VP trajectories" style="width:100%;height:215px;object-fit:contain" />
</div>

| Gaussian path | $p_t(\bx\vert\bx_1)$ | Trajectory $\bx_t$ | Conditional velocity $\bv(\bx_t,\bx_1,t)$ |
|---|---|---|---|
| VE (NCSN) | $\cN\left(\bx_1,\sigma_{1-t}^2\bI\right),\quad\sigma(0)=0$ | $\bx_1+\sigma_{1-t}\bepsilon$ | $-\dfrac{\sigma'_{1-t}}{\sigma_{1-t}}(\bx_t-\bx_1)=-\sigma'_{1-t}\bepsilon$ |
| VP (DDPM) | $\cN\left(\alpha_{1-t}\bx_1,\left(1-\alpha_{1-t}^2\right)\bI\right)$<br>$\alpha(t)=e^{-\frac{1}{2}\int_0^t\beta(s)ds}$ | $\alpha_{1-t}\bx_1+\sqrt{1-\alpha_{1-t}^2}\,\bepsilon$ | $\dfrac{\alpha'_{1-t}}{1-\alpha_{1-t}^2}(\alpha_{1-t}\bx_t-\bx_1)$ |
| Straight FM | $\cN\left(t\bx_1,(1-t)^2\bI\right)$ | $(1-t)\bx_0+t\bx_1,\quad \bx_0=\bepsilon$ | $\dfrac{\bx_1-\bx_t}{1-t}=\bx_1-\bx_0$ |

With the usual VE and VP schedules, $\bx_t$ is **nonlinear in $t$** and its velocity varies along the path.

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y., et al. Flow Matching for Generative Modeling, 2022</a></div>

---
clicks: 0
id: recap-cfm-training-and-sampling
class: theorems
---

# Recap of Previous Lecture

## CFM with Two-Sided Conditioning: Training and Sampling

From now on, use the deterministic limit $\sigma=0$:

$$
\bx_t=t\bx_1+(1-t)\bx_0,\qquad p_t(\bx|\bx_0,\bx_1)=\delta\bigl(\bx-\bx_t\bigr).
$$

<div class="block">

## Training

1. Sample ${\color{teal}(\bx_0,\bx_1)\sim p(\bx_0,\bx_1)}$, $t\sim U[0,1]$.
2. Compute noisy image $\bx_t=t\bx_1+(1-t)\bx_0$.
3. Compute loss $\cL=\left\|(\bx_1-\bx_0)-\bv_{\btheta}(\bx_t,t)\right\|^2$.

</div>

<div class="block">

## Sampling

1. Sample $\bx_0\sim {\color{teal}p_0(\bx)}$.
2. Solve the ODE to obtain $\bx_1$:

$$
\bx_1=\bpsi_1(\bx_0)=\ODESolve_v(\bx_0,\btheta,t_0=0,t_1=1).
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2210.02747">Lipman Y., et al. Flow Matching for Generative Modeling, 2022</a> · <a href="https://arxiv.org/abs/2302.00482">Tong A. et al. Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport, 2023.</a></div>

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
id: recap-discrete-diffusion-training-and-sampling
class: theorems
---

# Recap of Previous Lecture

## Discrete Diffusion for a Single Token

<div class="columns">
<section>

## Training

1. Sample $\bx_0\sim\pd$, $t\sim\Uniform\{1,\ldots,T\}$.
2. Sample the noisy token $\bx_t\sim\Cat(\bQ_{1:t}\bx_0)$.
3. Compute the target probabilities for $\bx_{t-1}$.

$$
\bq=\begin{cases}
\bx_0, & t=1,\\[4pt]
\dfrac{\bQ_t^\top\bx_t\odot\bQ_{1:t-1}\bx_0}{\bx_t^\top\bQ_{1:t}\bx_0}, & t=2,\ldots,T.
\end{cases}
$$

4. Predict $\bp=\bpi_{\btheta}(\bx_t,t)$.
5. Update $\btheta$ by SGD on the cross-entropy.

$$
\cL=\operatorname{mean}_{\text{batch}}\!\left[-\sum_{k=1}^K q_k\log p_k\right].
$$

</section>
<section>

## Sampling

1. Initialize $\bx_T$ from the terminal prior.

$$
\begin{aligned}
\bx_T&\sim\Cat(\bone/K) &&\text{(uniform diffusion)},\\
\bx_T&=\be_m &&\text{(absorbing diffusion)}.
\end{aligned}
$$

2. Sample the previous token for $t=T,\ldots,1$.

$$
\bx_{t-1}\sim\Cat\bigl(\bpi_{\btheta}(\bx_t,t)\bigr).
$$

3. Return the generated token $\bx_0$.

</section>
</div>

<div class="source"><a href="https://arxiv.org/abs/2107.03006">Austin J. et al. Structured denoising diffusion models in discrete state-spaces, 2021.</a></div>

<!--
At $t=1$, $\Ent(\bx_0,\bp)=-\log\pt(\bx_0|\bx_1)$ is the reconstruction loss.
Uniform time sampling averages the $T$ terms. Multiplying by $T$ recovers their
sum. The prior KL and posterior entropies are constant in $\btheta$ for a fixed
forward schedule and prior. For the all-mask prior, choose $\bar\alpha_T=0$.
-->

---
clicks: 0
id: outline
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br>Block Diffusion<br>Training and Sampling in Masked Diffusion Language Models</div></div></div>

</div>

---
clicks: 0
id: outline-2
section: "Discrete Diffusion"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br>Block Diffusion<br>Training and Sampling in Masked Diffusion Language Models</div></div></div>

</div>

---
clicks: 0
id: outline-7
section: "From Token to Sequence"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub"><strong>From Token to Sequence</strong><br>Absorbing Diffusion<br>Block Diffusion<br>Training and Sampling in Masked Diffusion Language Models</div></div></div>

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

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br><strong>Absorbing Diffusion</strong><br>Block Diffusion<br>Training and Sampling in Masked Diffusion Language Models</div></div></div>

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

Sample $\bX_0\sim\pd$, $t\sim\Uniform\{1,\ldots,T\}$.

</li>

<li>

Sample the noisy sequence $\bX_t$ by masking each token independently with probability $1-\bar\alpha_t$.

</li>

<li>

Compute the weight of the clean token in the posterior for $\bx_{t-1}^i$ at a masked position.

$$
\rho_t=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t},\qquad
\bq^i=\rho_t\bx_0^i+(1-\rho_t)\be_m \quad (\bx_t^i=\be_m).
$$

</li>

<li>

Predict the clean-token probabilities at all positions in one pass (include $t$ if time-conditioned).

$$
\bX_t
\xrightarrow{\NN_{\btheta}}
[\ell_{ki}]
\xrightarrow{\text{column-wise }\softmax}
\bP\in[0,1]^{(K-1)\times m},\qquad
P_{ki}=\pt(\bx_0^i=\be_k\mid\bX_t),\quad \be_k\ne\be_m.
$$

</li>

<li>

Update $\btheta$ by SGD on the weighted cross-entropy at masked positions.

$$
\cL=\operatorname{mean}_{\text{batch}}\!\left[
\rho_t\sum_{i:\,\bx_t^i=\be_m}\big[-\log\pt(\bx_0^i\mid\bX_t)\big]\right].
$$

</li>

</ol>

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and effective masked diffusion language models, 2024</a></div>

<!--
At a masked position the full reverse cross-entropy equals
$\Ent(\Bern(\rho_t))-\rho_t\log\pt(\bx_0^i\mid\bX_t)$. The binary entropy
depends only on the schedule. Copying a visible token gives zero loss.
At $t=1$, $\rho_1=1$ gives the reconstruction term.
-->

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

Initialize $\bX_T=\be_m\bone^\top$ from the all-mask terminal prior ($\bar\alpha_T=0$).

</li>

<li>

Sample the previous sequence $\bX_{t-1}$ given $\bX_t$ for $t=T,\ldots,1$.

<ol>

<li>

Predict the clean-token probabilities $P_{ki}=\pt(\bx_0^i=\be_k\mid\bX_t)$ for all positions in one pass.

</li>

<li>

Fill each mask independently with probability $\rho_t$, drawing its token from column $i$ of $\bP$.

$$
\bx_{t-1}^i\sim\Cat(\bp^i),\qquad p_k^i=\pt(\bx_{t-1}^i=\be_k\mid\bX_t)=
\begin{cases}
1-\rho_t,&\be_k=\be_m,\\
\rho_t P_{ki},&\be_k\ne\be_m,
\end{cases}
\qquad \rho_t=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t}.
$$

</li>

<li>

Copy each visible token, $\bx_{t-1}^i=\bx_t^i$.

</li>

</ol>

</li>

<li>

Return the fully unmasked sequence $\bX_0$ ($\rho_1=1$).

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
id: outline-block-diffusion
section: "Block Diffusion"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br><strong>Block Diffusion</strong><br>Training and Sampling in Masked Diffusion Language Models</div></div></div>

</div>

---
clicks: 2
id: autoregression-over-blocks
class: theorems
---

# Autoregression over Blocks

Can we keep extending a sequence while predicting several tokens in parallel?

<div v-click="1">

Split $m$ positions into $B$ consecutive blocks $I_b$ of size $s$. The tokens $\bX_0^{I_b}$ follow the clean prefix $\bX_0^{<b}$.

$$
\pt(\bX_0)=\prod_{b=1}^{B}
\underbrace{\pt\bigl(\bX_0^{I_b}\mid\bX_0^{<b}\bigr)}_{\text{masked diffusion within block }b}
$$

</div>
<div v-click="2">

<img src="/figs/block-factorization.svg" alt="The same six words grouped into six one-token blocks, two three-token blocks, or one full-sequence block." style="display:block;width:100%;max-width:1060px;margin:12px auto" />

Each box is one factor. We generate token by token at $s=1$ and denoise the full sequence at $s=m$.

One OpenWebText experiment split each window of $m=1024$ tokens into $B=64$ blocks of $s=16$ tokens.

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
| <code>We flew to</code> | <code>[MASK] York [MASK]</code> | <code>New</code> and <code>City</code> |

<div class="block" v-click="1">

## Training

1. Sample $\bX_0\sim\pd$, then draw a step $t_b\sim\Uniform\{1,\ldots,T\}$ independently for each block.
2. Mask each token in $I_b$ independently with probability $1-\bar\alpha_{t_b}$.
3. Update $\btheta$ by SGD on $\cL$.

$$
\cL=\operatorname{mean}_{\text{batch}}\!\left[
\sum_{b=1}^{B}\rho_{t_b}\sum_{i\in I_b}
[\bx_{t_b}^i=\be_m]\,
\Bigl[-\log\pt\Bigl(\bx_0^i\mid
\underbrace{\bX_0^{<b}}_{\text{clean prefix}},
\underbrace{\bX_{t_b}^{I_b}}_{\text{noisy block}}
\Bigr)\Bigr]\right].
$$

Concatenate the noisy and clean copies ($2m$ tokens) for **one forward pass over all blocks**. The attention mask lets each noisy block see only itself and the preceding clean blocks.

</div>

<div class="source"><a href="https://arxiv.org/abs/2503.09573">Arriola M. et al. Block Diffusion, 2025, Sec. 3.2 and Appendix B.3, Eq. (16).</a></div>

<!--
In this training example, “New” can use “York” on its right and “We flew to”
on its left. Both masked positions contribute to the sum. Each term uses
the clean prefix from the data, even when training on many blocks in parallel.
Future blocks and the clean version of the target block are hidden from its
denoiser. At masking probability $1/2$, a 16-token block has 8 masks on average.
Each block uses the same discrete-time loss as a full sequence.
Sampling one step uniformly averages the $T$ step losses. As in the
full-sequence training algorithm, the constant factor $T$ is omitted.
-->

---
clicks: 3
id: masked-block-diffusion-sampling
class: theorems
---

# Sampling One Block at a Time

<div class="block">

## Sampling

1. Place $s$ masks after the prompt. For $t=T,\ldots,1$, predict in parallel from the prefix and noisy block.
2. Fill masks independently with probability $\rho_t$. Draw tokens from their predictions. Copy visible tokens.
3. Append the completed block to the prefix. Repeat until the end-of-sequence token or the length limit.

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
the preceding state, [MASK] York [MASK]. In the last row, the next block can use
all six words in “We flew to New York City” as its prefix.
-->

---
clicks: 0
id: outline-4
section: "Training and Sampling in Masked Diffusion Language Models"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>Discrete Diffusion<div class="outline-sub">From Token to Sequence<br>Absorbing Diffusion<br>Block Diffusion<br><strong>Training and Sampling in Masked Diffusion Language Models</strong></div></div></div>

</div>

---
clicks: 2
id: what-does-the-denoiser-need-to-know
class: theorems
---

# What Does the Denoiser Need to Know?

Mask each continuation token independently with probability $\lambda$. At step $t$, this **mask rate** is $\lambda_t=1-\bar\alpha_t$.

<div class="columns">
<div>

| Mask rate | Observed input $\bX_{\mathrm{obs}}$ |
|---|---|
| $\lambda_{t_1}=0.2$ | <code>We flew to [MASK] York [MASK]</code> |
| $\lambda_{t_2}=0.8$ | <code>We flew to [MASK] York [MASK]</code> |

Should the chance of **New** in the first slot change?

</div>
<div v-click="1">

| Clean continuation after “We flew to” | Count |
|---|---:|
| <code>New York City</code> | 60 |
| <code>North York yesterday</code> | 20 |
| <code>Los Angeles yesterday</code> | 20 |

</div>
</div>
<div v-click="1">

Only the first two phrases contain **York**. From either phrase, the displayed input has probability

$$
w=\underbrace{\lambda}_{\text{mask 1}}\cdot
\underbrace{(1-\lambda)}_{\text{keep 2}}\cdot
\underbrace{\lambda}_{\text{mask 3}}.
$$

Given this input, **New** has probability $60w/(60w+20w)=3/4$ at both steps.
The optimal clean-token predictor only needs the visible tokens and their positions.

</div>
<div class="takeaway" v-click="2">

$$
\underbrace{\bbP(\bx_0^i=\be_k\mid\bX_{\mathrm{obs}},t)
=\bbP(\bx_0^i=\be_k\mid\bX_{\mathrm{obs}})}_{\text{denoiser can omit the time embedding}}
\qquad
\underbrace{\bbP(\bx_{t-1}^i\ne\be_m\mid\bx_t^i=\be_m)
=\rho_t}_{\text{sampler uses the schedule at step }t}.
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.03736">Ou J. et al. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data, 2024, Secs. 3.1–3.2.</a></div>

<!--
Return to the state just before New and City were filled together in the block
example. Treat the three words after the fixed prompt as three token positions.
The masking decisions are independent of the text as well as of one another.

For either compatible clean continuation, the likelihood of this particular
observation is 0.032 at a mask rate of 0.2 and 0.128 at a rate of 0.8.
The likelihood changes with the rate but is common to the two continuations
at each rate. In Bayes' rule this common factor cancels: their posterior
probabilities are 3/4 and 1/4. The incompatible continuation has probability
zero. In this corpus only the first continuation starts with New. In general
sum over all compatible continuations whose first word is New.
The mask rate is the cumulative probability of being masked at the chosen
level. In three positions the realized number of masks can be zero, one,
two or three at either rate in the table.

In the left equality, draw the step $t$ independently of the clean text,
as in training. Let $\bX_{\mathrm{obs}}=\bX_t$ denote the token array seen
by the network. The same array can occur at either step in the table.

The discrete training algorithm allowed an optional time input. Independent,
content-blind masking justifies using the masked sequence alone to predict
clean tokens. During training the rate controls how inputs are corrupted.
During sampling the schedule controls the probability of opening each mask.
If a step opens zero masks, the next step receives the same sequence.
A time-independent network's token predictions can then be reused with
the new step's reveal probability.
-->

---
clicks: 2
id: discrete-elbo-revisited
class: theorems
---

# How Should We Weight Different Mask Rates?

The mask rate $\lambda_t=1-\bar\alpha_t$ falls during generation. The ELBO weight for each masked token is

$$
\rho_t=\frac{\beta_t\bar\alpha_{t-1}}{1-\bar\alpha_t}
=\frac{\bar\alpha_{t-1}-\bar\alpha_t}{1-\bar\alpha_t}
=\frac{\overbrace{\lambda_t-\lambda_{t-1}}^{\text{interval width }\Delta\lambda_t}}{\lambda_t}.
$$

<div v-click="1">

Sum the step losses over a grid from $0$ to $1$. Refining any such grid gives the same integration measure $d\lambda/\lambda$.

</div>
<div class="block" v-click="2">

## Masked diffusion language model (MDLM)

Draw $\bX_0\sim\pd$, $\lambda\sim\Uniform(0,1)$. Mask each token independently with probability $\lambda$ to obtain $\bX_\lambda$.

$$
\cL_{\mathrm{MDLM}}=
\bbE_{\bX_0,\,\lambda,\,\bX_\lambda}\!\left[
\frac{1}{\lambda}\sum_{i:\,\bx_\lambda^i=\be_m}
\big[-\log\pt(\bx_0^i\mid\bX_\lambda)\big]\right].
$$

At $\lambda=0.1$, each position is a target with probability $0.1$ and receives weight $10$ when masked.

<div class="takeaway">

Draw one mask rate per training example. To generate, choose decreasing rates from $1$ to $0$.

</div>

The same model can take two steps ($1\to0.3\to0$) or three ($1\to0.6\to0.3\to0$).

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024, Secs. 3.3–3.5.</a></div>

<!--
Start with the finite-step loss from absorbing diffusion. It sums the clean-token
cross-entropies over masked positions, multiplied by rho_t. The numerator of
rho_t is the increase in the probability of being masked since the last grid
point. This turns the sum over time into a Riemann sum over mask rates.

For any monotone schedule covering the full interval, refining the grid gives
the same integral for this time-independent predictor. Sampling a uniform mask
rate gives a Monte Carlo estimate of that integral. The weight multiplies the
sum over masked positions. The cancellation with the probability of being
masked is in expectation. Interpret the endpoint at zero by a limit.
The objective uses the absorbing reverse model that copies visible tokens
and matches the posterior unmasking probability.

Generation starts with every continuation token masked at $\lambda=1$
and ends with all tokens filled at $\lambda=0$. Each arrow is one reverse
step. On the step from $0.6$ to $0.3$, each remaining mask opens with
probability $1-0.3/0.6=1/2$. The next prediction can use the tokens just revealed.
-->

---
clicks: 2
id: masked-diffusion-and-any-order-autoregression
class: theorems
---

# What If We Reveal One Token at a Time?

For <code>New York City</code>, training scores both missing words from <code>[MASK] York [MASK]</code> in one pass. If we fill **City** now, what context will the next pass use to predict **New**?

<div v-click="1">

Draw a uniform permutation $\pi$ of the $m$ positions. With the prompt fixed, reveal **one token per model call**.

| Start | Reveal position 2 | Reveal position 3 | Reveal position 1 |
|---|---|---|---|
| <code>[MASK] [MASK] [MASK]</code> | <code>[MASK] York [MASK]</code> | <code>[MASK] York City</code> | <code>New York City</code> |

This is autoregression in the order $2\to3\to1$. When predicting **New**, the model already sees **York City**.

</div>
<div class="block" v-click="2">

## A connection between training objectives

With independent masking and a **time-independent predictor**, the continuous masked-diffusion objective equals the average autoregressive loss over **uniformly random token orders**.

$$
\cL_{\mathrm{MDLM}}=
\bbE_{\bX_0,\,\pi}\sum_{j=1}^{m}
\big[-\log\pt(\bx_0^{\pi_j}\mid\bX_0^{\pi_{<j}})\big].
$$

$\bX_0^{\pi_{<j}}$ contains the tokens revealed before step $j$ together with their original positions.

</div>

<div class="source"><a href="https://arxiv.org/abs/2406.03736">Ou J. et al. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data, 2024, Sec. 3.3.</a></div>

<!--
Relate the random order to any-order ImageGPT. The predictor sees the revealed
values at their original positions. A fixed prompt is extra context throughout.
Both orders $2\to3\to1$ and $2\to1\to3$ visit the input with only York
visible. Training scores both missing words from that input. During generation,
accepting one word changes the context for predicting the other.

For a two-token check, follow one target position. Both positions are masked
with probability lambda squared. With the weight 1/lambda, its prediction
from empty context has coefficient $\int_0^1\lambda\,d\lambda=1/2$.
Only the target is masked with probability lambda times (1-lambda). Its
prediction given the other token has coefficient $\int_0^1(1-\lambda)\,d\lambda=1/2$.
These are exactly the probabilities of predicting that token first or second
in a uniformly random order. The equality averages losses for the same
time-independent predictor. Parallel updates and confidence-based selection
use other sampling rules.
-->

---
clicks: 2
id: algorithm-masked-diffusion-language-model-mdlm-2
class: theorems
---

# How Many Masks Does One Step Reveal?

Choose a reverse step from mask rate $\lambda$ to $\lambda'$, with $0\leq\lambda'<\lambda\leq1$.
On a forward absorbing trajectory, a token masked at $\lambda'$ is also masked at $\lambda$.

<div v-click="1">

$$
\underbrace{\bbP(\bx_{\lambda'}^i=\be_m\mid\bx_\lambda^i=\be_m)}_{\text{stay masked}}
=\frac{\lambda'}{\lambda},
\qquad
\underbrace{\bbP(\bx_{\lambda'}^i\ne\be_m\mid\bx_\lambda^i=\be_m)}_{\text{reveal}}
=1-\frac{\lambda'}{\lambda}.
$$

At $0.6\to0.3$, each mask in <code>[MASK] York [MASK]</code> opens independently with probability $1/2$.
We expect **one** reveal. A single pass can reveal zero, one or both tokens.

</div>
<div v-click="2">

| Sampling decision | Input used to predict the last word |
|---|---|
| Reveal **New** and **City** together | <code>We flew to [MASK] York [MASK]</code> |
| Reveal **New**, then predict again | <code>We flew to New York [MASK]</code> |

<div class="takeaway">

A coarser grid saves model calls by drawing more tokens per pass from the same context.

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2406.07524">Sahoo S. et al. Simple and Effective Masked Diffusion Language Models, 2024, Sec. 4.</a></div>

<!--
A mask at the smaller rate is one of the masks at the larger rate. Their
probabilities are lambda' and lambda, which gives the conditional ratio.
The sampler copies every visible token. When a mask opens, it draws a
clean token from the corresponding distribution predicted on this pass.
Two independent fair reveal decisions give probabilities 1/4, 1/2 and 1/4
for zero, one and two reveals. Recall the AA/BB example: drawing both
positions independently gave probability 1/2 to pairs absent from the data.
-->

---
clicks: 2
id: llada-confidence-based-unmasking
class: theorems
---

# Which Masked Position Should We Fill Next?

The denoiser sees <code>We flew to [MASK] York [MASK]</code>. Suppose this step must fill **one** position.

| Masked position | Candidate | Model probability (illustrative) |
|---|---|---|
| Before <code>York</code> | <code>New</code> | 0.94 |
| After <code>York</code> | <code>City</code> | 0.55 |

<div v-click="1">

A random choice gives each position probability $1/2$. **Low-confidence remasking** keeps the more confident candidate, **New**. The next pass predicts the last word from <code>We flew to New York [MASK]</code>.

</div>
<div class="block" v-click="2">

## Does the choice of position matter?

LLaDA-8B Base, a masked diffusion language model, generated 256 tokens in 256 steps with each rule.

| Position selection | GSM8K accuracy |
|---|---:|
| Random | 21.3% |
| Confidence-based | **70.0%** |

</div>

<div class="source"><a href="https://arxiv.org/abs/2502.09992">Nie S. et al. Large Language Diffusion Models, 2025, Sec. 2.4 and Appendix B.4, Table 9.</a></div>

<!--
The probability beside each candidate is the model's probability of that token
at that position. The example uses a fixed quota so that the two policies
differ only in which slot is filled. LLaDA keeps accepted tokens and leaves
low-confidence proposals masked for a fresh prediction on the next pass.
The toy scores above are illustrative. The GSM8K accuracies below come from
the same checkpoint and step budget in Table 9. They illustrate the effect
of the decoder's choice of positions in that experiment.
-->

---
clicks: 0
id: summary
class: summary
---

# Summary

- For sequences, the forward process factorizes over tokens. The reverse model uses the whole corrupted sequence to predict the tokens at step $t-1$ in parallel.
- With a reverse model that copies visible tokens and matches the unmasking probability, the absorbing ELBO weights the cross-entropy for each masked position's original token by $\rho_t$.
- Masked block diffusion generates blocks from left to right and uses the completed prefix at every denoising step.
- For $\lambda\sim\Uniform(0,1)$, MDLM weights the sum of masked-token cross-entropies by $1/\lambda$.
- With independent masking and a time-independent predictor, the continuous masked-diffusion objective equals the average AR loss over uniformly random token orders.
- On a step from $\lambda$ to $\lambda'<\lambda$, the absorbing sampler reveals each mask with probability $1-\lambda'/\lambda$. LLaDA uses confidence to choose which positions to fill next.
