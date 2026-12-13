---
theme: ../theme
layout: default
title: "Deep Generative Models — Lecture 4"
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
download: false
info: false
favicon: "data:,"
clicks: 0
id: deep-generative-models
class: cover
---

<div class="cover-kicker">MIPT & YSDA · AUTUMN 2026</div>

# Deep Generative Models

<div class="cover-lecture">Lecture 4</div>

Roman Isachenko

<div class="cover-institute">Moscow Institute of Physics and Technology<br>Yandex School of Data Analysis</div>

---
clicks: 0
id: recap-of-previous-lecture
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## MLE for LVM

$$
\sum_{i=1}^n\log\pt(\bx_i)=\sum_{i=1}^n\log\int\pt(\bx_i|\bz_i)p(\bz_i)d\bz_i\rightarrow\max_{\btheta}.
$$

</div>
<div class="block">

## A Naive Lower Bound

$$
\begin{aligned}
\log\pt(\bx)&=\log\bbE_{p(\bz)}\pt(\bx|\bz)\geq\bbE_{p(\bz)}\log\pt(\bx|\bz)\\
&\approx\frac{1}{K}\sum_{k=1}^K\log\pt(\bx|\bz_k),\qquad\text{where }\bz_k\sim p(\bz).
\end{aligned}
$$

</div>
<div class="block">

## Variational Evidence Lower Bound (ELBO)

$$
\cL_{q,\btheta}(\bx)=\bbE_q\log\frac{\pt(\bx,\bz)}{q(\bz)}
$$

$$
\log\pt(\bx)=\cL_{q,\btheta}(\bx)+\KL(q(\bz)\|\pt(\bz|\bx))\geq\cL_{q,\btheta}(\bx).
$$

</div>

---
clicks: 0
id: recap-of-previous-lecture-2
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Variational Evidence Lower Bound (ELBO)

$$
\cL_{q,\btheta}(\bx)=\bbE_q\log\frac{\pt(\bx,\bz)}{q(\bz)}\leq\log\pt(\bx)
$$

$$
{\color{olive}\cL_{q,\btheta}(\bx)}=\int q(\bz)\log\frac{\pt(\bx,\bz)}{q(\bz)}d\bz=\bbE_q\log\pt(\bx|\bz)-\KL(q(\bz)\|p(\bz))
$$

</div>
<div class="block">

## Log-Likelihood Decomposition

$$
\log\pt(\bx)={\color{olive}\bbE_q\log\pt(\bx|\bz)-\KL(q(\bz)\|p(\bz))}+\KL(q(\bz)\|\pt(\bz|\bx)).
$$

</div>
<ul>
<li>

Maximize the ELBO as a surrogate for log-likelihood:

$$
\max_{\btheta}\log\pt(\bx)\quad\longrightarrow\quad\max_{q,\btheta}\cL_{q,\btheta}(\bx)
$$

</li>
<li>

Maximizing the ELBO with respect to the variational distribution $q$ is equivalent to minimizing the KL divergence:

$$
\argmax_q\cL_{q,\btheta}(\bx)\equiv\argmin_q\KL(q(\bz)\|\pt(\bz|\bx)).
$$

</li>
</ul>

---
clicks: 0
id: recap-of-previous-lecture-3
class: theorems
---

# Recap of Previous Lecture

$$
\begin{aligned}
\cL_{q,\btheta}(\bx)&=\bbE_q\log\pt(\bx|\bz)-\KL(q(\bz)\|p(\bz))\\
&=\bbE_q\left[\log\pt(\bx|\bz)-\log\frac{q(\bz)}{p(\bz)}\right]\rightarrow\max_{q,\btheta}.
\end{aligned}
$$

<div class="block">

## Variational Posterior

$$
q^*(\bz)=\argmax_q\cL_{q,\btheta^*}(\bx)=\argmin_q\KL(q(\bz)\|p_{\btheta^*}(\bz|\bx))=p_{\btheta^*}(\bz|\bx).
$$

</div>
<div class="block">

## Amortized Variational Inference

We restrict the family of possible distributions $q(\bz)$ to a parametric class $q_{\bphi}(\bz|\bx)$, <span style="color: teal">conditioned on data $\bx$</span> and <span style="color: #8854c0">parameterized by $\bphi$</span>.

</div>
<div class="block">

## Gradient Update

$$
\begin{bmatrix}\bphi_k\\\btheta_k\end{bmatrix}
=\left.\begin{bmatrix}
\bphi_{k-1}+\eta\cdot\nabla_{\bphi}\cL_{\bphi,\btheta}(\bx)\\
\btheta_{k-1}+\eta\cdot\nabla_{\btheta}\cL_{\bphi,\btheta}(\bx)
\end{bmatrix}\right|_{(\bphi_{k-1},\btheta_{k-1})}
$$

</div>

---
clicks: 0
id: recap-of-previous-lecture-4
class: theorems
---

# Recap of Previous Lecture

$$
\cL_{\bphi,\btheta}(\bx)=\bbE_q\log\pt(\bx|\bz)-\KL(q_{\bphi}(\bz|\bx)\|p(\bz))\rightarrow\max_{\bphi,\btheta}.
$$

<div class="block">

## Gradient $\nabla_{\btheta}\cL_{\bphi,\btheta}(\bx)$

$$
\begin{aligned}
\nabla_{\btheta}\cL_{\bphi,\btheta}(\bx)&=\int q_{\bphi}(\bz|\bx)\nabla_{\btheta}\log\pt(\bx|\bz)d\bz\\
&\approx\nabla_{\btheta}\log\pt(\bx|\bz^*),\quad\bz^*\sim q_{\bphi}(\bz|\bx).
\end{aligned}
$$

</div>
<div class="block">

## Gradient $\nabla_{\bphi}\cL_{\bphi,\btheta}(\bx)$

$$
\begin{aligned}
\nabla_{\bphi}\cL_{\bphi,\btheta}(\bx)&=\int p(\bepsilon)\nabla_{\bphi}\log\pt(\bx|\bg_{\bphi}(\bx,\bepsilon))d\bepsilon-\nabla_{\bphi}\KL(q_{\bphi}(\bz|\bx)\|p(\bz))\\
&\approx\nabla_{\bphi}\log\pt(\bx|\bg_{\bphi}(\bx,\bepsilon^*))-\nabla_{\bphi}\KL(q_{\bphi}(\bz|\bx)\|p(\bz))
\end{aligned}
$$

</div>
<div class="block">

## Reparametrization: A Gaussian Example

$$
\begin{aligned}
p(\bepsilon)&=\cN(0,\bI);\quad q_{\bphi}(\bz|\bx)=\cN(\bmu_{\bphi}(\bx),\bsigma^2_{\bphi}(\bx)).\\
\bz&=\bg_{\bphi}(\bx,\bepsilon)=\bsigma_{\bphi}(\bx)\odot\bepsilon+\bmu_{\bphi}(\bx).
\end{aligned}
$$

</div>

---
clicks: 0
id: recap-of-previous-lecture-5
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Training

<ol>
<li>

Sample $\bx\sim\pd(\bx)$, $\bepsilon\sim p(\bepsilon)$.

</li>
<li>

Reparametrize $\bz=\bg_{\bphi}(\bx,\bepsilon)$.

</li>
<li>

Compute the ELBO:

$$
\cL_{\bphi,\btheta}(\bx)\approx\log\pt(\bx|\bz)-\KL(q_{\bphi}(\bz|\bx)\|p(\bz)).
$$

</li>
<li>

Update $\bphi$, $\btheta$ via stochastic gradient ascent.

</li>
</ol>
</div>
<div class="block">

## Sampling

1. Sample $\bz\sim p(\bz)=\cN(0,\bI)$.
2. Sample $\bx\sim\pt(\bx|\bz)$.

</div>
<div>

**Note:** The encoder $q_{\bphi}(\bz|\bx)$ isn't needed during generation.

</div>

<div class="source"><a href="https://arxiv.org/abs/1312.6114">Kingma D. P., Welling M. Auto-Encoding Variational Bayes, 2013</a></div>

---
clicks: 0
id: recap-of-previous-lecture-6
class: theorems
---

# Recap of Previous Lecture

$$
\cL_{\bphi,\btheta}(\bx)=\bbE_q\log\pt(\bx|\bz)-\KL(q_{\bphi}(\bz|\bx)\|p(\bz))
$$

<div class="columns balanced" style="grid-template-columns: 3fr 2fr; gap: 28px; margin: 16px 0">
<img src="/figs/VAE.png" alt="Variational autoencoder with stochastic encoder and decoder" class="wide-figure" style="height: 310px; margin: 0" />
<img src="/figs/vae_scheme.png" alt="Probabilistic graphical model for the variational autoencoder" class="wide-figure" style="height: 310px; margin: 0" />
</div>

<div class="columns" style="grid-template-columns: 1fr 1fr 1fr; gap: 28px; margin-top: 18px">
<div>

## Encoder $q_{\bphi}(\bz|\bx)$

Predicts $\bmu_{\bphi}(\bx)$ and $\bsigma_{\bphi}(\bx)$.

</div>
<div>

## Decoder $\pt(\bx|\bz)$

Predicts parameters of the data distribution.

</div>
<div>

## Prior $p(\bz)$

Typically $\cN(0,\bI)$; used for sampling.

</div>
</div>

<div class="source"><a href="http://ijdykeman.github.io/ml/2016/12/21/cvae.html">Image credit: http://ijdykeman.github.io/ml/2016/12/21/cvae.html</a><br><a href="https://arxiv.org/abs/1906.02691">Kingma D. P., Welling M. An Introduction to Variational Autoencoders, 2019</a></div>

---
clicks: 0
id: outline
class: theorems
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>ELBO Surgery and Optimal VAE Prior</div></div>
<div class="outline-item"><span>02</span><div>Discrete Latent VAEs<div class="outline-sub">Discrete VAE Latent Representations<br>Vector Quantized VAE (VQ-VAE)</div></div></div>
<div class="outline-item"><span>03</span><div>Likelihood-Free Learning</div></div>

</div>

---
clicks: 0
id: outline-2
section: "ELBO Surgery and Optimal VAE Prior"
---

# Outline

<div class="course-outline">

<div class="outline-item current"><span>01</span><div>ELBO Surgery and Optimal VAE Prior</div></div>
<div class="outline-item"><span>02</span><div>Discrete Latent VAEs<div class="outline-sub">Discrete VAE Latent Representations<br>Vector Quantized VAE (VQ-VAE)</div></div></div>
<div class="outline-item"><span>03</span><div>Likelihood-Free Learning</div></div>

</div>

---
clicks: 2
id: elbo-surgery
class: theorems
---

# ELBO Surgery

$$
\frac{1}{n}\sum_{i=1}^n\cL_{\bphi,\btheta}(\bx_i)=\frac{1}{n}\sum_{i=1}^n\Bigl[\bbE_{q_{\bphi}(\bz|\bx_i)}\log\pt(\bx_i|\bz)-\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))\Bigr].
$$

<div class="block" v-click="1">

## Theorem

$$
\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))={\color{#8854c0}\KL(\qagg(\bz)\|p(\bz))}+{\color{teal}\bbI_q[\bx,\bz]};
$$

</div>

<div v-click="2">

<div class="takeaway">

## Aggregated Variational Posterior

$$
\qagg(\bz)=\frac{1}{n}\sum_{i=1}^n q_{\bphi}(\bz|\bx_i)
$$

</div>

- $\bbI_q[\bx,\bz]$ is the mutual information between $\bx$ and $\bz$ under the data distribution $\pd(\bx)$ and $q_{\bphi}(\bz|\bx)$.
- <span style="color: #8854c0">The first term</span> encourages $\qagg(\bz)$ to match the prior $p(\bz)$.
- <span style="color: teal">The second term</span> reduces the information about $\bx$ encoded in $\bz$.

</div>

<div class="source"><a href="http://approximateinference.org/accepted/HoffmanJohnson2016.pdf">Hoffman M. D., Johnson M. J. ELBO Surgery: Yet Another Way to Carve Up the Variational Evidence Lower Bound, 2016</a></div>

---
clicks: 4
id: elbo-surgery-2
class: theorems
---

# ELBO Surgery

$$
\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))=\KL(\qagg(\bz)\|p(\bz))+\bbI_q[\bx,\bz].
$$

<div class="block">

## Proof

$$ {1|1-2|1-3|all} {at:1}
\begin{gathered}
\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))=\frac{1}{n}\sum_{i=1}^n\int q_{\bphi}(\bz|\bx_i)\log\frac{q_{\bphi}(\bz|\bx_i)}{p(\bz)}d\bz\\
=\frac{1}{n}\sum_{i=1}^n\int q_{\bphi}(\bz|\bx_i)\log\frac{{\color{#8854c0}\qagg(\bz)}{\color{teal}q_{\bphi}(\bz|\bx_i)}}{{\color{#8854c0}p(\bz)}{\color{teal}\qagg(\bz)}}d\bz\\
=\int\frac{1}{n}\sum_{i=1}^n q_{\bphi}(\bz|\bx_i)\log{\color{#8854c0}\frac{\qagg(\bz)}{p(\bz)}}d\bz+\frac{1}{n}\sum_{i=1}^n\int q_{\bphi}(\bz|\bx_i)\log{\color{teal}\frac{q_{\bphi}(\bz|\bx_i)}{\qagg(\bz)}}d\bz\\
=\KL(\qagg(\bz)\|p(\bz))+\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|\qagg(\bz))
\end{gathered}
$$

<div v-click="4">

$$
\bbI_q[\bx,\bz]=\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|\qagg(\bz)).
$$

</div>
</div>

<div class="source"><a href="http://approximateinference.org/accepted/HoffmanJohnson2016.pdf">Hoffman M. D., Johnson M. J. ELBO Surgery: Yet Another Way to Carve Up the Variational Evidence Lower Bound, 2016</a></div>

---
clicks: 4
id: elbo-surgery-3
class: derivation theorems
---

# ELBO Surgery

<div class="block">

## Revisiting the ELBO

$$ {1|all} {at:1}
\begin{aligned}
\frac{1}{n}\sum_{i=1}^n\cL_{\bphi,\btheta}(\bx_i)&=\frac{1}{n}\sum_{i=1}^n\left[\bbE_{q_{\bphi}(\bz|\bx_i)}\log\pt(\bx_i|\bz)-\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))\right]\\
&=\underbrace{\frac{1}{n}\sum_{i=1}^n\bbE_{q_{\bphi}(\bz|\bx_i)}\log\pt(\bx_i|\bz)}_{\text{Reconstruction Loss}}-\underbrace{\vphantom{\sum_{i=1}^n}\bbI_q[\bx,\bz]}_{\text{Mutual Information}}-\underbrace{\vphantom{\sum_{i=1}^n}\KL(\qagg(\bz)\|{\color{teal}p(\bz)})}_{\text{Marginal KL}}
\end{aligned}
$$

</div>
<div class="takeaway" v-click="2">

The **prior distribution** $p(\bz)$ only appears in the **Marginal KL** term.

</div>
<div class="block" v-click="3">

## Optimal VAE Prior

$$
\KL(\qagg(\bz)\|p(\bz))=0\quad\Leftrightarrow\quad p(\bz)=\qagg(\bz)=\frac{1}{n}\sum_{i=1}^n q_{\bphi}(\bz|\bx_i).
$$

<div class="takeaway" v-click="4">

Hence, the **optimal prior** $p(\bz)$ is the **aggregated variational posterior** $\qagg(\bz)$.

</div>
</div>

<div class="source"><a href="http://approximateinference.org/accepted/HoffmanJohnson2016.pdf">Hoffman M. D., Johnson M. J. ELBO Surgery: Yet Another Way to Carve Up the Variational Evidence Lower Bound, 2016</a></div>

---
clicks: 1
id: marginal-kl
class: theorems
---

# Marginal KL

$$
\KL(\qagg(\bz)\|p(\bz))
$$

<div class="columns" style="gap: 24px; margin: 16px 0">
<div class="takeaway" style="margin: 0">

## Training

The decoder receives $\bz\sim q_{\bphi}(\bz|\bx_i)$; over the training set, $\bz\sim\qagg(\bz)$.

</div>
<div class="takeaway" style="margin: 0">

## Sampling (generation)

The decoder receives $\bz\sim p(\bz)$, then generates $\bx\sim\pt(\bx|\bz)$.

</div>
</div>

<div class="columns" style="gap: 24px; align-items: start; margin-top: 20px">
<div>

- $q_{\bphi}(\bz|\bx)=\cN(\bmu_{\bphi}(\bx),\bsigma^2_{\bphi}(\bx))$ is unimodal.
- A mismatch between the prior and the aggregated posterior can degrade sample quality. Matching these distributions does not by itself eliminate blurriness.

</div>
<div>

<img v-click="1" src="/figs/agg_posterior.png" alt="Mismatch between a multimodal aggregated posterior and the VAE prior" class="wide-figure" style="height: 300px; margin: 0" />

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/1505.05770">Rezende D. J., Mohamed S. Variational Inference with Normalizing Flows, 2015</a></div>

---
clicks: 0
id: matching-the-prior-which-kl-vanishes
class: interactive-slide
---

<script setup>
import MarginalKLDemo from './components/MarginalKLDemo.vue'
</script>

# Matching the Prior: Which KL Vanishes?

$$
\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))={\color{#8854c0}\KL(\qagg(\bz)\|p(\bz))}+{\color{teal}\bbI_q[\bx,\bz]}.
$$

<MarginalKLDemo />

<div class="source"><a href="http://approximateinference.org/accepted/HoffmanJohnson2016.pdf">Hoffman M. D., Johnson M. J. ELBO Surgery: Yet Another Way to Carve Up the Variational Evidence Lower Bound, 2016</a></div>

<!-- Keep the encoder fixed. Ask which term vanishes when the prior becomes the aggregated posterior, then select Matched prior. The mutual information stays unchanged; the average conditional KL equals it. The curves are an original one-dimensional illustration of the identity. -->

---
clicks: 2
id: elbo-surgery-in-modern-latent-models
class: theorems
---

# ELBO Surgery in Modern Latent Models

Jointly learn an **autoencoder** and a **generative prior**.

$$
\text{Average conditional KL}={\color{#8854c0}\text{Marginal KL}}+{\color{teal}\text{Mutual Information}}.
$$

<div v-click="1" style="margin-top: 24px">
<div role="group" aria-label="Input through encoder, latent code and decoder to output. A learned prior supplies latent codes for generation. Reconstruction needs informative codes; generation needs a prior that models the aggregated posterior." style="display: grid; grid-template-columns: 120px 44px 200px 44px 180px 44px 200px 44px 160px; grid-template-rows: 86px 42px 82px; align-items: center; text-align: center; width: 1036px; margin: 0 auto">

<div>

Input<br />$\bx$

</div>
<div aria-hidden="true">→</div>
<div style="border: 1px solid #dae3e9; padding: 12px 8px">

<strong>Encoder</strong><br />$q_{\bphi}(\bz|\bx)$

</div>
<div aria-hidden="true">→</div>
<div style="border: 1px solid #dae3e9; padding: 12px 8px">

<strong>Latent code</strong><br />$\bz$

</div>
<div aria-hidden="true">→</div>
<div style="border: 1px solid #dae3e9; padding: 12px 8px">

<strong>Decoder</strong><br />$\pt(\bx|\bz)$

</div>
<div aria-hidden="true">→</div>
<div>

Output<br />$\hat{\bx}$

</div>

<div style="grid-column: 5; grid-row: 2; color: #8854c0">↑ Sampling</div>
<div style="grid-column: 5; grid-row: 3; border: 1px solid #8854c0; padding: 10px 8px">

<span style="color: #8854c0">Learned prior</span><br />$p(\bz)$

</div>
<div style="grid-column: 1 / 4; grid-row: 2 / 4; padding-right: 20px; color: teal">Reconstruction needs<br />informative latent codes.</div>
<div style="grid-column: 7 / 10; grid-row: 2 / 4; padding-left: 20px; color: #8854c0">

Generation needs a prior<br />that models $\qagg(\bz)$.

</div>

</div>

<div class="takeaway" style="margin-top: 20px">

Latents that **reconstruct well** may be **hard for the prior to model**.

</div>

</div>
<div class="block" v-click="2" style="margin-top: 20px">

**GenFirst (2026)** studies this balance when the autoencoder and generative prior are trained jointly.

</div>

<div class="source"><a href="http://approximateinference.org/accepted/HoffmanJohnson2016.pdf">Hoffman M. D., Johnson M. J. ELBO Surgery: Yet Another Way to Carve Up the Variational Evidence Lower Bound, 2016</a><br /><a href="https://arxiv.org/abs/2608.29335">Zheng G. et al. GenFirst: Generation Before Reconstruction for Stable End-to-End Latent Generative Modeling, 2026</a></div>

<!--
Recall the preceding ELBO surgery identity: average the conditional KL over the
data. Reconstruction requires information about x in z, while the KL regularizer
penalizes both mutual information and the mismatch between q_agg and the prior.
The prior arrow denotes sampling; during training, its target is the distribution
of latent codes. The diagram is an original illustration of these two requirements.
GenFirst motivates joint training because reconstruction-oriented latents can be
difficult to generate. This is a conceptual connection, not a claim that GenFirst
optimizes the two surgery terms separately or that its collapse mechanism is
caused by the mutual-information penalty. Do not introduce posterior entropy or
the detailed training schedule on this slide.
-->

---
clicks: 2
id: from-elbo-to-squared-error
class: theorems
---

# From ELBO to Squared Error

Fix the encoder $q_{\bphi}(\bz|\bx)$, prior $p(\bz)$ and decoder variance $\sigma^2>0$; optimize only $\btheta$.

$$
\bbE_{\pd(\bx)}\cL_{\bphi,\btheta}(\bx)=\bbE_{\pd(\bx)q_{\bphi}(\bz|\bx)}\log\pt(\bx|\bz)-\underbrace{\bbE_{\pd(\bx)}\KL(q_{\bphi}(\bz|\bx)\|p(\bz))}_{\text{constant w.r.t. }\btheta}.
$$

<div class="takeaway" v-click="1">

The **conditional KL is constant in $\btheta$**, not necessarily zero. At $p=\qagg$:

$$
\underbrace{\KL(\qagg(\bz)\|p(\bz))}_{\text{Marginal KL}}=0,\qquad\underbrace{\frac{1}{n}\sum_{i=1}^n\KL(q_{\bphi}(\bz|\bx_i)\|p(\bz))}_{\text{Average conditional KL}}=\bbI_q[\bx,\bz].
$$

</div>

<div class="block" v-click="2">

## Gaussian Decoder: Squared Reconstruction Error

$$
\pt(\bx|\bz)=\cN(\bmu_{\btheta}(\bz),\sigma^2\bI)\quad\Rightarrow\quad\log\pt(\bx|\bz)=-\frac{\|\bx-\bmu_{\btheta}(\bz)\|_2^2}{2\sigma^2}+\text{const}.
$$

$$
\argmax_{\btheta}\bbE_{\pd(\bx)}\cL_{\bphi,\btheta}(\bx)=\argmin_{\btheta}\bbE_{\pd(\bx)q_{\bphi}(\bz|\bx)}\|\bx-\bmu_{\btheta}(\bz)\|_2^2.
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2510.21890">Lai C. H. et al. The Principles of Diffusion Models, 2025</a></div>

---
clicks: 2
id: why-are-vae-generations-blurry
class: theorems
---

# Why are VAE Generations Blurry?

Keep the encoder, prior and Gaussian decoder variance fixed. Maximizing ELBO gives

$$
\argmin_{\btheta}\bbE_{\pd(\bx)q_{\bphi}(\bz|\bx)}\|\bx-\bmu_{\btheta}(\bz)\|_2^2.
$$

<div class="block" v-click="1">

## Optimal Decoder Mean

The optimal decoder mean is the **conditional expectation**:

$$
\bmu^*(\bz)=\bbE_{q_{\bphi}(\bx|\bz)}[\bx]=\frac{\bbE_{\pd(\bx)}[q_{\bphi}(\bz|\bx)\cdot\bx]}{\bbE_{\pd(\bx)}[q_{\bphi}(\bz|\bx)]}
$$

</div>
<div class="block" v-click="2">

## Blurriness from Averaging

- $\pd(\bx)$ and $q_{\bphi}(\bz|\bx)$ give us the aggregated posterior $\qagg(\bz)$.
- If $\bx\neq\bx'$ map to overlapping latent regions, $\bmu^*(\bz)$ averages over unrelated inputs.
- This leads to **blurry, non-distinct outputs**.

</div>

<div class="source"><a href="https://arxiv.org/abs/2510.21890">Lai C. H. et al. The Principles of Diffusion Models, 2025</a></div>

---
clicks: 0
id: outline-3
section: "Discrete Latent VAEs"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>ELBO Surgery and Optimal VAE Prior</div></div>
<div class="outline-item current"><span>02</span><div>Discrete Latent VAEs<div class="outline-sub"><strong>Discrete VAE Latent Representations</strong><br>Vector Quantized VAE (VQ-VAE)</div></div></div>
<div class="outline-item"><span>03</span><div>Likelihood-Free Learning</div></div>

</div>

---
clicks: 2
id: discrete-vae-latents
class: theorems
---

# Discrete VAE Latents

<div class="block">

## Motivation

- VAE has used **continuous** latent variables $\bz$.
- For some modalities, **discrete** representations $\bz$ may be a more natural choice.
- Advanced autoregressive models are highly effective for distributions over discrete variables (for example, transformers process discrete tokens).

</div>
<div class="block" v-click="1">

## ELBO

$$
\cL_{\bphi,\btheta}(\bx)=\bbE_{q_{\bphi}(\bz|\bx)}\log\pt(\bx|\bz)-\KL(q_{\bphi}(\bz|\bx)\|p(\bz))\rightarrow\max_{\bphi,\btheta}.
$$

</div>
<div v-click="2">

- Apply the reparametrization trick to obtain unbiased gradients.
- Use Gaussian distributions for $q_{\bphi}(\bz|\bx)$ and $p(\bz)$ to compute the KL analytically.

</div>

---
clicks: 3
id: discrete-vae-latents-2
class: theorems
---

# Discrete VAE Latents

<div class="block">

## Assumptions

<ul>
<li>

Let $c\sim\Cat(\bpi)$, where

$$
\bpi=(\pi_1,\dots,\pi_K),\quad\pi_k=P(c=k),\quad\sum_{k=1}^K\pi_k=1.
$$

</li>
<li>

For tokenizer training, fix $p(c)=\Uniform\{1,\dots,K\}$.

</li>
</ul>
</div>
<div class="block" v-click="1">

## ELBO

$$
\cL_{\bphi,\btheta}(\bx)=\bbE_{q_{\bphi}(c|\bx)}\log\pt(\bx|c)-{\color{olive}\KL(q_{\bphi}(c|\bx)\|p(c))}\rightarrow\max_{\bphi,\btheta}.
$$

$$ {1|1-2|all} {at:2}
\begin{aligned}
{\color{olive}\KL(q_{\bphi}(c|\bx)\|p(c))}&=\sum_{k=1}^K q_{\bphi}(k|\bx)\log\frac{q_{\bphi}(k|\bx)}{p(k)}\\
&={\color{#8854c0}\sum_{k=1}^K q_{\bphi}(k|\bx)\log q_{\bphi}(k|\bx)}{\color{teal}-\sum_{k=1}^K q_{\bphi}(k|\bx)\log p(k)}\\
&={\color{#8854c0}-\Ent(q_{\bphi}(c|\bx))}+{\color{teal}\log K}.
\end{aligned}
$$

</div>

---
clicks: 1
id: discrete-vae-latents-3
class: theorems
---

# Discrete VAE Latents

$$
\cL_{\bphi,\btheta}(\bx)=\bbE_{q_{\bphi}(c|\bx)}\log\pt(\bx|c)+\Ent(q_{\bphi}(c|\bx))-\log K\rightarrow\max_{\bphi,\btheta}.
$$

<div v-click="1">

- The encoder should output a discrete distribution $q_{\bphi}(c|\bx)$.
- We need an analogue of the reparametrization trick for discrete $q_{\bphi}(c|\bx)$.
- The decoder $\pt(\bx|c)$ must take a discrete random variable $c$ as input.

<img src="/figs/vae-encoder.png" alt="Continuous Gaussian encoder to be adapted to discrete latent variables" class="wide-figure" style="height: 145px; margin: 12px auto" />
<img src="/figs/vae-decoder.png" alt="Decoder to be conditioned on a discrete random variable" class="wide-figure" style="height: 150px; margin: 12px auto" />
</div>

<div class="source"><a href="https://arxiv.org/abs/2403.18103">Chan S. Tutorial on Diffusion Models for Imaging and Vision, 2024</a></div>

---
clicks: 0
id: outline-4
section: "Vector Quantized VAE (VQ-VAE)"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>ELBO Surgery and Optimal VAE Prior</div></div>
<div class="outline-item current"><span>02</span><div>Discrete Latent VAEs<div class="outline-sub">Discrete VAE Latent Representations<br><strong>Vector Quantized VAE (VQ-VAE)</strong></div></div></div>
<div class="outline-item"><span>03</span><div>Likelihood-Free Learning</div></div>

</div>

---
clicks: 3
id: vector-quantization
class: theorems
---

<script setup>
import VectorQuantizationDemo from './components/VectorQuantizationDemo.vue'
</script>

# Vector Quantization

A **codebook** contains $K$ vectors: $\{\be_k\}_{k=1}^K$, with $\be_k\in\bbR^L$.

<div v-click="1">

$$
\bz_q=\bq(\bz)=\be_{k^*},\quad\text{where }k^*=\argmin_k\|\bz-\be_k\|.
$$

</div>
<div class="columns" style="grid-template-columns: 1fr 1.1fr; gap: 32px; align-items: center; margin-top: 8px">
<div>
<div class="block" v-click="2">

## Codebook Collapse

Only a small subset of entries is used across the data.

</div>
<div class="block" v-click="3">

## Restart an Unused Code

Move it to an encoder output; assignments and Voronoi regions change.

</div>
</div>
<div v-click="1">
<VectorQuantizationDemo :stage="$clicks >= 3 ? 2 : $clicks >= 2 ? 1 : 0" />
</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/2004.02088">Zhao Y. et al. Feature Quantization Improves GAN Training, 2020</a> · <a href="https://arxiv.org/abs/2309.15505">Mentzer F. et al. Finite Scalar Quantization: VQ-VAE Made Simple, 2023</a></div>

<!-- Click 1: drag one encoder output (arrows/Home after focus). Click 2: a fixed toy dataset uses only two of eight codes. Click 3: restart e_4 at one of the SAME encoder outputs; three codes are now used. This is an illustration, not an optimization run or a guarantee of full codebook utilization. The old position and usage count remain visible in the handout. Unequal frequencies alone are not collapse. Unlike posterior collapse, this is underuse of the dictionary. At the final algorithm, point out that the codebook loss only updates selected entries; the stage-2 prior does not retrain the tokenizer. -->

---
clicks: 3
id: vector-quantized-vae-vq-vae
class: theorems
---

# Vector Quantized VAE (VQ-VAE)

- The encoder outputs a continuous vector $\bz_e=\NN_{e,\bphi}(\bx)\in\bbR^L$.
- Quantization **deterministically** maps $\bz_e$ to its quantized codebook vector $\bz_q$.
- The decoder is conditioned on codebook entries $\be_c$, i.e., via $\pt(\bx|\be_c)$ (instead of $\pt(\bx|c)$).

<div class="block" v-click="1">

## Deterministic Variational Posterior


$$
q_{\bphi}(c=k^*|\bx)=\begin{cases}
1,\quad\text{for }k^*=\argmin_k\|\bz_e-\be_k\|;\\
0,\quad\text{otherwise}.
\end{cases}
$$

<div v-click="2">

$$
\KL(q_{\bphi}(c|\bx)\|p(c))=-\underbrace{\Ent(q_{\bphi}(c|\bx))}_{=0}+\log K=\log K.
$$

</div>
</div>
<div v-click="3">

**Constant KL:** The aggregated posterior is not pushed toward the uniform prior. We therefore fit a prior to it in a second stage.

</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

---
clicks: 4
id: vector-quantized-vae-vq-vae-forward
class: theorems
---

<script setup>
import VqSpatialPath from './components/VqSpatialPath.vue'
</script>

# Vector Quantized VAE (VQ-VAE): Forward

Quantize each of the $M=WH$ vectors using the **same codebook**.

<VqSpatialPath />

<div class="block" v-click="1">

## ELBO

<div class="math-chain" style="margin: 8px 0; text-align: center">
<span>

$\displaystyle\cL_{\bphi,\btheta}(\bx)=\bbE_{q_{\bphi}(\bc|\bx)}\log\pt(\bx|\bz_q(\bc))-M\log K$

</span>
<span v-click="2">

$\displaystyle{}=\log\pt(\bx|\bz_q)-M\log K.$

</span>
</div>
</div>
<div v-click="3">

The deterministic map and independent uniform training prior give $\KL=M\log K$.

</div>
<div v-click="4">

**Challenge:** The $\argmin$ operation is non-differentiable.

</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

<!-- At each (i,j), the encoder produces an L-dimensional vector. Quantization stores one index c_ij; codebook lookup gives z_q(c)_ij = e_{c_ij}. Equal colors in the code map and decoder inputs denote equal codebook vectors, not equal channel values. Quantization is pointwise; this does not imply independent code usage across the dataset. The next slide's Jacobian treats the spatial tensors as flattened vectors; straight-through copies each location's gradient. -->

---
clicks: 4
id: vector-quantized-vae-vq-vae-backward
class: theorems
---

<script setup>
import VqGradientPath from './components/VqGradientPath.vue'
</script>

# Vector Quantized VAE (VQ-VAE): Backward

<div class="block">

## ELBO

$$
\cL_{\bphi,\btheta}(\bx)=\log\pt(\bx|\bz_q)-M\log K,\quad\bz_{q,m}=\be_{c_m},\quad m=1,\dots,M.
$$

</div>
<VqGradientPath v-click="1" :backward="$clicks >= 2" style="height: 170px; margin: 12px auto" />
<div class="block" v-click="2">

## Straight-Through Gradient Estimator

$$ {1|1-2|all} {at:3}
\begin{aligned}
\frac{\partial\log p(\bx|\bz_q,\btheta)}{\partial\bphi}&=\frac{\partial\log\pt(\bx|\bz_q)}{\partial\bz_q}\cdot{\color{red}\frac{\partial\bz_q}{\partial\bphi}}\\
&=\frac{\partial\log\pt(\bx|\bz_q)}{\partial\bz_q}\cdot{\color{red}\frac{\partial\bz_q}{\partial\bz_e}}\cdot\frac{\partial\bz_e}{\partial\bphi}\\
&\approx\frac{\partial\log\pt(\bx|\bz_q)}{\partial\bz_q}\cdot\frac{\partial\bz_e}{\partial\bphi}
\end{aligned}
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

---
clicks: 2
id: vq-vae-learning-a-prior-over-codes
class: theorems
---

# VQ-VAE: Learning a Prior over Codes

The **tokenizer** (encoder + quantizer) produces $M=WH$ codes: $\bc=(c_1,\dots,c_M)$.

<div class="block">

## Target: Aggregated Posterior (ELBO Surgery)

$$
p_{\bpsi}(\bc)\approx\qagg(\bc)=\frac{1}{n}\sum_{i=1}^n q_{\bphi}(\bc|\bx_i).
$$

</div>
<div class="block" v-click="1">

## Training

1. Fix the trained tokenizer and decoder.
2. Encode the training images $\bx_i$ into code maps $\bc_i$.
3. Fit the **autoregressive prior** (Lecture 1) by maximum likelihood:

$$
\sum_{i=1}^n\log p_{\bpsi}(\bc_i)=\sum_{i=1}^n\sum_{m=1}^M\log p_{\bpsi}(c_{i,m}|c_{i,1},\dots,c_{i,m-1})\rightarrow\max_{\bpsi}.
$$

</div>
<div class="takeaway" v-click="2">

$p_{\bpsi}(\bc)$ → **code map** → **codebook lookup** → **decoder** → $\bx$.

</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

---
clicks: 0
id: vector-quantized-vae-2-vq-vae-2
class: theorems
---

# Vector Quantized VAE-2 (VQ-VAE-2)

VQ-VAE-2 combines code maps at **multiple resolutions**.

<div class="block">

## Sample Diversity: Learned Autoregressive Priors

<img src="/figs/vqvae2_diversity.png" alt="Class-conditional samples from VQ-VAE-2 with learned autoregressive priors, compared with BigGAN deep" class="wide-figure" style="height: 390px; margin: 12px auto" />
</div>

<div class="source"><a href="https://arxiv.org/abs/1906.00446">Razavi A., van den Oord A., Vinyals O. Generating Diverse High-Fidelity Images with VQ-VAE-2, 2019</a></div>

---
clicks: 1
id: vector-quantized-vae-vq-vae-final-algorithm
class: theorems
---

# Vector Quantized VAE (VQ-VAE): Final algorithm

<div class="columns" style="grid-template-columns: 1.9fr 1fr; gap: 30px">
<div class="block" style="margin: 0">

## Training

**Stage 1: tokenizer.**

<ol style="margin: 0">
<li>

Sample $\bx\sim\pd(\bx)$.

</li>
<li>

Compute encoder outputs $\bz_{e,m}=\NN_{e,\bphi}(\bx)_m$.

</li>
<li>

Compute the quantized representation at each location:

$$
c_m=\argmin_k\|\bz_{e,m}-\be_k\|_2,\quad\bz_{q,m}=\be_{c_m}.
$$

</li>
<li>

Compute the ELBO with the uniform training prior:

$$
\cL_{\bphi,\btheta}(\bx)=\log\pt(\bx|\bz_q)-M\log K.
$$

</li>
<li>

Compute the loss with codebook and commitment terms:

$$
\begin{aligned}
\cL&=-\cL_{\bphi,\btheta}(\bx)+\sum\nolimits_{m=1}^M\big\|\sg[\bz_{e,m}]-\be_{c_m}\big\|_2^2\\
&\quad+\beta\sum\nolimits_{m=1}^M\big\|\bz_{e,m}-\sg[\be_{c_m}]\big\|_2^2.
\end{aligned}
$$

</li>
<li>

Update $\bphi$, $\btheta$ and $\{\be_k\}$ (straight-through for $\bphi$).

</li>
</ol>
</div>
<div class="block" v-click="1" style="margin: 0">

## Sampling

After **Stage 2: prior training**, fix all parameters.

<ol>
<li>

Sample the code map $\bc\sim p_{\bpsi}(\bc)$ autoregressively.

</li>
<li>

Compute $\bz_{q,m}=\be_{c_m}$ at each location.

</li>
<li>

Sample $\bx\sim\pt(\bx|\bz_q)$.

</li>
</ol>
</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/1711.00937">van den Oord A., Vinyals O., Kavukcuoglu K. Neural Discrete Representation Learning, 2017</a></div>

---
clicks: 0
id: outline-5
section: "Likelihood-Free Learning"
---

# Outline

<div class="course-outline">

<div class="outline-item"><span>01</span><div>ELBO Surgery and Optimal VAE Prior</div></div>
<div class="outline-item"><span>02</span><div>Discrete Latent VAEs<div class="outline-sub">Discrete VAE Latent Representations<br>Vector Quantized VAE (VQ-VAE)</div></div></div>
<div class="outline-item current"><span>03</span><div>Likelihood-Free Learning</div></div>

</div>

---
clicks: 2
id: likelihood-based-models
class: theorems
---

# Likelihood-Based Models

<div class="columns" style="gap: 30px">
<div class="block" style="margin: 0">

## Poor Likelihood<br>High-Quality Samples

$$
p_1(\bx)=\frac{1}{n}\sum_{i=1}^n\cN(\bx|\bx_i,\epsilon\bI)
$$

If $\epsilon$ is very small, this model produces excellent, sharp samples but achieves poor likelihoods on test data.

</div>
<div class="block" v-click="1" style="margin: 0">

## High Likelihood<br>Poor Samples

$$
p_2(\bx)=0.01p(\bx)+0.99p_{\text{noise}}(\bx)
$$

$$
\begin{aligned}
&\log\left[0.01p(\bx)+0.99p_{\text{noise}}(\bx)\right]\\
&\quad\geq\log[0.01p(\bx)]\\
&\quad=\log p(\bx)-\log100
\end{aligned}
$$

This model contains mostly noisy, irrelevant samples; for high dimensions, $\log p(\bx)$ scales linearly with $m$.

</div>
</div>
<div v-click="2" style="margin-top: 20px">

- Likelihood isn't always a suitable metric for evaluating generative models.
- Sometimes, the likelihood function can't even be computed exactly.

</div>

<div class="source"><a href="https://arxiv.org/abs/1511.01844">Theis L., van den Oord A., Bethge M. A Note on the Evaluation of Generative Models, 2015</a></div>

---
clicks: 3
id: likelihood-free-learning
class: theorems
---

# Likelihood-Free Learning

<div class="block">

## Motivation

We're interested in approximating the true data distribution $\pd(\bx)$.
Instead of searching over all distributions, let's learn a model $\pt(\bx)\approx\pd(\bx)$.

</div>
<div v-click="1">

Suppose we have two sets of samples:

- $\{\bx_i\}_{i=1}^{n_1}\sim\pd(\bx)$ — real data;
- $\{\bx_i\}_{i=1}^{n_2}\sim\pt(\bx)$ — generated (fake) data.

</div>
<div v-click="2">

Define a discriminative model (classifier):

$$
p(y=1|\bx)=P(\bx\sim\pd(\bx));\quad p(y=0|\bx)=P(\bx\sim\pt(\bx))
$$

</div>
<div class="block" v-click="3">

## Assumption

The generative model $\pt(\bx)$ matches $\pd(\bx)$ if a discriminative model $p(y|\bx)$ can't distinguish between them — that is, if $p(y=1|\bx)=0.5$ for every $\bx$.

</div>

---
clicks: 3
id: generative-adversarial-networks-gan
class: theorems
---

# Generative Adversarial Networks (GAN)

- The more expressive the discriminator $p(y|\bx)$, the closer we get to the optimal $\pt(\bx)$.
- Standard classifiers are trained by minimizing cross-entropy loss $-\bbE_{\hat p(\bx,y)}\log p(y|\bx)$ with $\hat p(\bx,y)=\frac{1}{2}\bbI_{y=1}\pd(\bx)+\frac{1}{2}\bbI_{y=0}\pt(\bx)$.

<div class="block" v-click="1">

## Cross-Entropy for Discriminator

$$
\min_{p(y|\bx)}\left[-\bbE_{\pd(\bx)}\log p(y=1|\bx)-\bbE_{\pt(\bx)}\log p(y=0|\bx)\right]
$$

$$
\max_{p(y|\bx)}\left[\bbE_{\pd(\bx)}\log p(y=1|\bx)+\bbE_{\pt(\bx)}\log p(y=0|\bx)\right]
$$

</div>
<div class="block" v-click="2">

## Generative Model

Suppose $\pt(\bx,\bz)=\pt(\bx|\bz)p(\bz)$, where $p(\bz)$ is a base distribution, and $\pt(\bx|\bz)=\delta(\bx-\bG_{\btheta}(\bz))$ is deterministic.

</div>

<div class="takeaway" v-click="3">

**Connection to VAEs:** Both models sample $\bz\sim p(\bz)$. A VAE then samples $\bx\sim\pt(\bx|\bz)$; here, the decoder is **deterministic**: $\bx=\bG_{\btheta}(\bz)$.

</div>

<div class="source"><a href="https://arxiv.org/abs/1406.2661">Goodfellow I. J. et al. Generative Adversarial Networks, 2014</a></div>

---
clicks: 3
id: generative-adversarial-networks-gan-2
class: theorems
---

# Generative Adversarial Networks (GAN)

<div class="block">

## Log-Likelihood for Discriminative Model

$$
\max_{p(y|\bx)}\left[\bbE_{\pd(\bx)}\log p(y=1|\bx)+\bbE_{\pt(\bx)}\log p(y=0|\bx)\right]
$$

</div>
<div v-click="1">

- **Discriminator:** A classifier $p_{\bphi}(y=1|\bx)=D_{\bphi}(\bx)\in[0,1]$, distinguishing real and generated samples. The discriminator aims to **maximize** log-likelihood.
- **Generator:** The generative model $\bx=\bG_{\btheta}(\bz),\;\bz\sim p(\bz)$, seeks to fool the discriminator. The generator aims to **minimize** the same log-likelihood objective.

</div>
<div class="block" v-click="2">

## GAN Objective

$$
\min_G\max_D\left[\bbE_{\pd(\bx)}\log D(\bx)+\bbE_{\pt(\bx)}\log(1-D(\bx))\right]
$$

<div v-click="3">

$$
\min_G\max_D\left[\bbE_{\pd(\bx)}\log D(\bx)+\bbE_{p(\bz)}\log(1-D(\bG(\bz)))\right]
$$

**The last step is LOTUS** (Law of the Unconscious Statistician): use $\bx=\bG(\bz)$ to rewrite the expectation over $\pt(\bx)$ as an expectation over $p(\bz)$.

</div>
</div>

<div class="source"><a href="https://arxiv.org/abs/1406.2661">Goodfellow I. J. et al. Generative Adversarial Networks, 2014</a></div>

---
clicks: 0
id: summary
class: summary
---

# Summary

<ul>
<li>

ELBO surgery gives insights into the prior's influence in VAEs; the optimal prior is the aggregated variational posterior.

</li>
<li>

With a Gaussian decoder, averaging over distinct inputs that share a latent region can produce blurry outputs even when the prior matches the aggregated posterior.

</li>
<li>

VQ-VAE learns discrete codes; a second stage fits their aggregated posterior with a generative prior.

</li>
<li>

The straight-through gradient estimator allows gradients to pass as if quantization were an identity operation during backpropagation.

</li>
<li>

Likelihood is not always a suitable metric for evaluating generative models; likelihood-free learning motivates the use of discriminative models to match distributions.

</li>
<li>

GANs formulate distribution matching as a minimax game between a generator and a discriminator.

</li>
</ul>
