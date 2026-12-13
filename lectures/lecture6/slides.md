---
theme: ../theme
layout: default
title: "Deep Generative Models — Lecture 6"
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

<div class="cover-lecture">Lecture 6</div>

Roman Isachenko

<div class="cover-institute">Moscow Institute of Physics and Technology<br>Yandex School of Data Analysis</div>

---
clicks: 0
id: recap-of-previous-lecture
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Objective

$$
\min_{\btheta}\max_{\bphi}\left[\bbE_{\pd(\bx)}\log D_{\bphi}(\bx)+\bbE_{p(\bz)}\log(1-D_{\bphi}(\bG_{\btheta}(\bz)))\right]
$$

</div>

<div class="block">

## Optimal Discriminator and Jensen-Shannon Divergence

For fixed $G$, write the bracketed objective as $V(G,D)$:

$$
D^*(\bx)=\frac{\pd(\bx)}{\pd(\bx)+\pt(\bx)},\qquad
V(G,D^*)=2\,\JSD(\pd(\bx)\,\|\,\pt(\bx))-2\log2.
$$

</div>

<img src="/figs/gan_1.png" alt="GAN mode collapse during training" style="height: 160px; width: 100%; object-fit: contain;" />

Mode collapse refers to the phenomenon where the generator in a GAN produces only one or a few different modes of the distribution.


<div class="source"><a href="https://arxiv.org/abs/1406.2661">Goodfellow I. J. et al. Generative Adversarial Networks, 2014</a><br><a href="https://arxiv.org/abs/1611.02163">Metz L. et al. Unrolled Generative Adversarial Networks, 2016</a></div>

---
clicks: 0
id: recap-of-previous-lecture-2
class: theorems
---

# Recap of Previous Lecture

GAN losses also train the reconstruction stage of a **latent generative model**.

<div class="block">

## Stage 1: Train the Autoencoder

A fixed pretrained network $F$ defines the perceptual loss for reconstruction $\hat{\bx}$:

$$
\cL_{\text{perc}}=\|F(\bx)-F(\hat{\bx})\|_2^2.
$$

Train a discriminator $D$ to separate real and reconstructed image patches; train the autoencoder to fool $D$.

A KL-autoencoder also uses weak KL regularization.

</div>
<div class="block">

## Stage 2: Freeze the Autoencoder and Learn a Prior

Fit the distribution of its latent codes — the **aggregated posterior**.

**VQGAN:** sample a code map $\bc$ from an AR prior, look up its embeddings $\bz_q(\bc)$, then decode.

$$
\bc\sim p_{\bpsi}(\bc)\;\longrightarrow\;\bz_q(\bc)\;\longrightarrow\;\hat{\bx}.
$$

**KL-autoencoder:** a diffusion prior over continuous latents.

$$
\bepsilon\sim\cN(\bzero,\bI)\;\longrightarrow\;\bz\sim p_{\bpsi}(\bz)\;\longrightarrow\;\hat{\bx}.
$$

</div>

<div class="source"><a href="https://arxiv.org/abs/2012.09841">Esser P., Rombach R., Ommer B. Taming Transformers for High-Resolution Image Synthesis, 2021</a><br><a href="https://arxiv.org/abs/2112.10752">Rombach R. et al. High-Resolution Image Synthesis with Latent Diffusion Models, 2022</a></div>

<!--
The preceding GAN objective now supplies the adversarial reconstruction criterion. Recall the two distinct stages: train perceptual/adversarial reconstruction, then freeze the representation and learn its code distribution for generation. VQGAN and the KL-autoencoder are examples, not an exhaustive taxonomy. The next recap returns to the limitations of the standard GAN objective and motivates Wasserstein distance. A separate slide is needed because the existing GAN/theoretical-results recaps concern distribution matching and collapse, not the two-stage latent construction; appending the full perceptual formula and both sampling chains would mix topics and crowd those slides. The feature loss is the same schematic expression as in the preceding body; F stays frozen while gradients pass through it, whereas D is trained. Diffusion is only a prior-family pointer, not a new algorithm here. Weak KL does not guarantee a Gaussian aggregated posterior.
-->

---
clicks: 0
id: recap-of-previous-lecture-3
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Standard GAN Objective

$$
\min_{\btheta}\max_{\bphi}\left[\bbE_{\pd(\bx)}\log D_{\bphi}(\bx)+\bbE_{p(\bz)}\log(1-D_{\bphi}(\bG_{\btheta}(\bz)))\right]
$$

</div>
<div class="block">

## Theoretical Results

- Both the data distribution $\pd(\bx)$ and the generative distribution $\pt(\bx)$ are supported on low-dimensional manifolds.
- If $\pd(\bx)$ and $\pt(\bx)$ are disjoint, a smooth optimal discriminator can exist!

For such low-dimensional, disjoint manifolds:

$$
\KL(\pd\,\|\,\pt)=\KL(\pt\,\|\,\pd)=\infty,\qquad\JSD(\pd\,\|\,\pt)=\log2
$$

</div>


<div class="source"><a href="https://arxiv.org/abs/1904.08994">Weng L. From GAN to WGAN, 2019</a><br><a href="https://arxiv.org/abs/1701.04862">Arjovsky M., Bottou L. Towards Principled Methods for Training Generative Adversarial Networks, 2017</a></div>

---
clicks: 0
id: recap-of-previous-lecture-4
class: theorems
---

# Recap of Previous Lecture

<img src="/figs/discrete_wasserstein.png" alt="Transport plan between two discrete distributions" style="height: 130px; width: 100%; object-fit: contain;" />

<div class="block">

## Wasserstein Distance

$$
\begin{aligned}
W(\pi\|p)&=\inf_{\gamma\in\Gamma(\pi,p)}\bbE_{(\bx_1,\bx_2)\sim\gamma}\|\bx_1-\bx_2\|\\
&=\inf_{\gamma\in\Gamma(\pi,p)}\int\|\bx_1-\bx_2\|\gamma(\bx_1,\bx_2)d\bx_1d\bx_2
\end{aligned}
$$

- $\gamma(\bx_1,\bx_2)$ is the transport plan: the amount of “dirt” assigned from $\bx_1$ to $\bx_2$.
- $\Gamma(\pi,p)$ denotes the set of all joint distributions $\gamma(\bx_1,\bx_2)$ with marginals $\pi$ and $p$ ($\int\gamma(\bx_1,\bx_2)d\bx_1=p(\bx_2)$, $\int\gamma(\bx_1,\bx_2)d\bx_2=\pi(\bx_1)$).
- $\gamma(\bx_1,\bx_2)$ is the mass, $\|\bx_1-\bx_2\|$ is the distance.

</div>


<div class="source"><a href="https://udlbook.github.io/udlbook/">Prince S. J. D. Understanding Deep Learning, 2023</a><br><a href="https://arxiv.org/abs/1701.07875">Arjovsky M., Chintala S., Bottou L. Wasserstein GAN, 2017</a></div>

---
clicks: 0
id: recap-of-previous-lecture-5
class: theorems
---

# Recap of Previous Lecture

On a compact data space $\cX$:

<div class="block">

## Dependence on Generator Parameters

For a feedforward generator $\bG_{\btheta}$ with Lipschitz activations and $\bbE_{p(\bz)}\|\bz\|<\infty$, $W(\pd\|\pt)$ is continuous in $\btheta$ and differentiable almost everywhere.

</div>

<div>

<div class="block">

## Convergence of Distributions

For a fixed distribution $\pi$ and a sequence $p_t$ on $\cX$, as $t\to\infty$:

$$
\KL(\pi\|p_t)\to0
\quad\Longrightarrow\quad\JSD(\pi\|p_t)\to0
\quad\Longrightarrow\quad W(\pi\|p_t)\to0
$$

The first implication also holds for $\KL(p_t\|\pi)\to0$; the converses need not hold.

</div>

<div class="takeaway">

**Wasserstein can capture distributions getting closer even when their supports do not overlap.**

</div>

</div>

<div class="source"><a href="https://arxiv.org/abs/1701.07875">Arjovsky M., Chintala S., Bottou L. Wasserstein GAN, 2017</a></div>

<!-- The preceding parallel-lines example in Lecture 5 illustrates both properties. Continuity and almost-everywhere differentiability do not guarantee a nonzero gradient or successful WGAN training. The generator statement uses the feedforward-network corollary in the cited paper; its conditions include standard affine layers and Lipschitz activations. -->

---
clicks: 0
id: recap-of-previous-lecture-6
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Theorem (Kantorovich-Rubinstein Duality)

$$
W(\pd\|\pt)=\frac1K\max_{\|f\|_L\leq K}\left[\bbE_{\pd(\bx)}f(\bx)-\bbE_{\pt(\bx)}f(\bx)\right],
$$

where $f:\bbR^m\rightarrow\bbR$ is $K$-Lipschitz continuous ($\|f\|_L\leq K$).

</div>
<div class="block">

## WGAN Objective

$$
\min_{\btheta}{\color{#8854c0}W(\pd\|\pt)}\approx\min_{\btheta}{\color{#8854c0}\max_{\bphi\in\bPhi}\left[\bbE_{\pd(\bx)}f_{\bphi}(\bx)-\bbE_{p(\bz)}f_{\bphi}(\bG_{\btheta}(\bz))\right]}.
$$

</div>

- The discriminator $D$ is replaced by function $f$: in WGAN, it is known as the **critic**, which is *not* a classifier.
- If the weights $\bphi$ are restricted to a compact set $\bPhi=[-c,c]^d$, then $f_{\bphi}(\bx)$ is $K$-Lipschitz continuous.

$$
\begin{aligned}
K\cdot W(\pd\|\pt)&=\max_{\|f\|_L\leq K}\left[\bbE_{\pd(\bx)}f(\bx)-\bbE_{\pt(\bx)}f(\bx)\right]\\
&\geq\max_{\bphi\in\bPhi}\left[\bbE_{\pd(\bx)}f_{\bphi}(\bx)-\bbE_{\pt(\bx)}f_{\bphi}(\bx)\right]
\end{aligned}
$$


<div class="source"><a href="https://arxiv.org/abs/1701.07875">Arjovsky M., Chintala S., Bottou L. Wasserstein GAN, 2017</a></div>

---
clicks: 0
id: recap-of-previous-lecture-7
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## Frechet Inception Distance (FID)

Use Inception image embeddings $\bz=\bff(\bx)$; compare Gaussian approximations of their distributions:

$$
\begin{aligned}
\FID(\pd,\pt)&=\|\bmu_{\text{data}}-\bmu_{\btheta}\|^2\\
&\quad+\tr\left[\bSigma_{\text{data}}+\bSigma_{\btheta}-2\left(\bSigma_{\text{data}}^{1/2}\bSigma_{\btheta}\bSigma_{\text{data}}^{1/2}\right)^{1/2}\right].
\end{aligned}
$$

FID depends on the feature network, Gaussian approximation and sample size; it may not correlate with human evaluation.

</div>
<div class="block">

## CMMD: Comparing CLIP Image Embeddings

For CLIP image-embedding distributions $P,Q$, use a Gaussian kernel $k$:

$$
\MMD_k^2(P,Q)=\bbE k(\bz,\bz')+\bbE k(\bw,\bw')-2\bbE k(\bz,\bw).
$$

Here $\bz,\bz'\sim P$ and $\bw,\bw'\sim Q$ are mutually independent. This compares more than means and covariances.

</div>

<div class="source"><a href="https://arxiv.org/abs/1706.08500">Heusel M. et al. GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium, 2017</a><br><a href="https://arxiv.org/abs/2401.09603">Jayasumana S. et al. Rethinking FID: Towards a Better Evaluation Metric for Image Generation, 2024</a></div>

---
clicks: 0
id: recap-of-previous-lecture-8
class: theorems
---

# Recap of Previous Lecture

- $\cS_{\text{data}}=\{\bx_i\}_{i=1}^n\sim\pd(\bx)$ - real samples;
- $\cS_{\btheta}=\{\bx_i\}_{i=1}^n\sim\pt(\bx)$ - generated samples.

Define a binary function:

$$
\bbI(\bx,\cS)=\begin{cases}1,&\text{if }\exists\,\bx'\in\cS:\|\bx-\bx'\|_2\leq\|\bx'-\NN_k(\bx',\cS)\|_2;\\0,&\text{otherwise.}\end{cases}
$$

$$
\text{Pr}(\cS_{\text{data}},\cS_{\btheta})=\frac1n\sum_{\bx\in\cS_{\btheta}}\bbI(\bx,\cS_{\text{data}});\quad\text{Rec}(\cS_{\text{data}},\cS_{\btheta})=\frac1n\sum_{\bx\in\cS_{\text{data}}}\bbI(\bx,\cS_{\btheta}).
$$

<img src="/figs/pr_k_nearest.png" alt="Precision and recall from nearest-neighbor manifolds" style="height: 165px; width: 100%; object-fit: contain;" />

Embed the samples using a pretrained network (as in FID).


<div class="source"><a href="https://arxiv.org/abs/1904.06991">Kynkäänniemi T. et al. Improved Precision and Recall Metric for Assessing Generative Models, 2019</a></div>

---
clicks: 0
id: recap-of-previous-lecture-9
class: theorems
---

# Recap of Previous Lecture

<div class="block">

## CLIP: Learn from Image–Caption Pairs

$$
s_{\text{CLIP}}(\bx,t)=\cos\!\left(\bff_{\text{img}}(\bx),\bff_{\text{text}}(t)\right).
$$

</div>

**PickScore** learns human preferences; **VQAScore / GenEval / DPG-Bench** assess compositional correctness beyond CLIP similarity.

<div class="takeaway">

## Human Evaluation

**No automated metric is perfect.** Validate model quality with human judgments across multiple criteria.

For image editing, assess:

1. **Instruction relevance:** Was the requested change made?
2. **Preservation:** Did content that should stay unchanged remain intact?
3. **Visual defects:** Were artifacts or distortions introduced?

</div>

<div class="source"><a href="https://arxiv.org/abs/2103.00020">Radford A. et al. Learning Transferable Visual Models From Natural Language Supervision, 2021</a> · <a href="https://arxiv.org/abs/2305.01569">Kirstain Y. et al. Pick-a-Pic: An Open Dataset of User Preferences for Text-to-Image Generation, 2023</a><br><a href="https://arxiv.org/abs/2404.01291">Lin Z. et al. Evaluating Text-to-Visual Generation with Image-to-Text Generation, 2024</a><br><a href="https://arxiv.org/abs/2310.11513">Ghosh D. et al. GenEval: An Object-Focused Framework for Evaluating Text-to-Image Alignment, 2023</a> · <a href="https://arxiv.org/abs/2403.05135">Hu X. et al. ELLA (DPG-Bench), 2024</a> · <a href="https://habr.com/ru/companies/yandex/articles/1058630/">Yandex. Alice AI ART 2.0</a></div>

<!--
Merged the learned-metric and human-evaluation recaps at the author's request.
The full Alice AI ART 2.0 illustration remains in the preceding lecture's body;
this recap retains its three image-editing criteria without repeating the examples.
-->

---
clicks: 0
id: outline
class:
---

# Outline

<div class="course-outline">
<div class="outline-item"><span>01</span><div>Langevin Dynamics</div></div>

<div class="outline-item"><span>02</span><div>Score Matching<div class="outline-sub">Denoising Score Matching<br>Noise-Conditioned Score Network (NCSN)</div></div></div>

</div>

---
clicks: 0
id: outline-2
section: "Langevin Dynamics"
class:
---

# Outline

<div class="course-outline">
<div class="outline-item current"><span>01</span><div>Langevin Dynamics</div></div>

<div class="outline-item"><span>02</span><div>Score Matching<div class="outline-sub">Denoising Score Matching<br>Noise-Conditioned Score Network (NCSN)</div></div></div>

</div>

---
clicks: 2
id: energy-landscape
class: theorems
---

# Learning an Energy Landscape

- **Autoregressive models and flows:** model a normalized density.
- **VAEs and GANs:** generate data points through latent variables.

<div class="columns balanced" style="grid-template-columns: 1fr 1.1fr;">
<div>

- **An EBM assigns an energy** $E_{\btheta}(\bx)$ to each data point $\bx$.

<div v-click="1">

- **Plausible data points have lower energy.** Several wells can represent different modes.
- Learn **relative energies**: lowering energy on training data alone is not enough.

</div>
</div>
<img src="/figs/energy-landscape.svg" alt="One-dimensional energy landscape with two wells; plausible data points have low energy and arrows point downhill" style="height: 310px; width: 100%; object-fit: contain;" />
</div>

<div class="takeaway" v-click="2">

Minimizing energy searches for a low-energy data point.<br>
**How can we sample from the whole distribution?**

</div>

<div class="source"><a href="https://yann.lecun.org/exdb/publis/pdf/lecun-06.pdf">LeCun Y. et al. A Tutorial on Energy-Based Learning, 2006</a><br><a href="https://www.linkedin.com/pulse/energy-based-models-stan-fedotov-phd-udyne/">Fedotov S. Energy-based models and why we might want to use them, 2026</a></div>

<!-- Narrative: recall normalized-density models and latent-variable generators, then introduce the energy assigned to a data point. Reveal multiple modes and relative energy learning, then distinguish searching for one point from sampling a distribution. The next slide parameterizes the energy with a neural network and defines its density. Original one-dimensional illustration: E(x) = -log p(x) + const, with its minimum set to zero, for an equally weighted Gaussian mixture with means +/-1.5 and sigma=0.7. This is also the first-coordinate marginal of the later two-dimensional demo; the slide needs no extra coordinate or slice notation. -->

---
clicks: 2
id: energy-based-models
class: theorems
---

# Energy-Based Models

<div class="block">

## A Neural Network Defines the Energy

Use a scalar network $E_{\btheta}(\bx)=\NN_{\btheta}(\bx)\in\bbR$, with weights $\btheta$ learned from data.

$$
\hat p_{\btheta}(\bx)=e^{-E_{\btheta}(\bx)}>0,\qquad\pt(\bx)=\frac{\hat p_{\btheta}(\bx)}{Z_{\btheta}},\qquad Z_{\btheta}=\int\hat p_{\btheta}(\bx)d\bx
$$

- Lower energy means higher density; energy minima are density modes.
- We require $0<Z_{\btheta}<\infty$, but computing it is usually intractable.

</div>
<div class="block" v-click="1">

## Log-Density Gradient

The normalizing constant disappears when we differentiate with respect to $\bx$:

$$
\nabla_{\bx}\log\pt(\bx)=-\nabla_{\bx}E_{\btheta}(\bx)-\underbrace{\nabla_{\bx}\log Z_{\btheta}}_{=0}=-\nabla_{\bx}E_{\btheta}(\bx)
$$

</div>
<div v-click="2">

With a fixed energy model, gradient descent in $\bx$ searches for a mode.<br>
**Sampling must also reproduce the spread and probability mass of each mode.**

</div>

<div class="source"><a href="https://yann.lecun.org/exdb/publis/pdf/lecun-06.pdf">LeCun Y. et al. A Tutorial on Energy-Based Learning, 2006</a></div>

---
clicks: 2
id: langevin-dynamics
class: theorems
---

# Langevin Dynamics

<div class="block">

## Theorem (Informal)

Starting from $\bx_0$, the following dynamics approximately samples $\pt$ under suitable regularity conditions, for small $\eta$ and sufficiently many steps:

$$
\begin{aligned}
\bx_{l+1}&=\bx_l+\frac\eta2\nabla_{\bx_l}\log\pt(\bx_l)+\sqrt\eta\,\bepsilon_l\\
&=\bx_l-\frac\eta2\nabla_{\bx_l}E_{\btheta}(\bx_l)+\sqrt\eta\,\bepsilon_l,\qquad\bepsilon_l\sim\cN(0,\bI).
\end{aligned}
$$

</div>
<div class="columns balanced" v-click="1" style="grid-template-columns: 1.2fr 1fr;">
<div>

- **Without noise:** descend toward an energy minimum.
- **With noise:** explore the energy landscape.
- Update $\bx$; keep the model parameters $\btheta$ fixed.

</div>
<img src="/figs/langevin_dynamic.png" alt="Langevin trajectories follow the negative energy gradient with added Gaussian noise" style="height: 180px; width: 100%; object-fit: contain;" />
</div>


<div class="takeaway" v-click="2">

**Energy gradients suffice for approximate sampling; $Z_{\btheta}$ is never evaluated.**

</div>

<div class="source"><a href="https://arxiv.org/abs/2510.21890">Lai C. H. et al. The Principles of Diffusion Models, 2025</a></div>

<!-- The continuous Langevin diffusion has stationary density p_theta under suitable conditions. This unadjusted discretization at fixed nonzero eta generally has a biased invariant distribution; finite simulation time also limits mixing. The same eta/2 and sqrt(eta) convention is used in the demo and subsequent score-based sampler. -->

---
clicks: 0
id: langevin-dynamics-why-add-noise
class: interactive-slide
---

<script setup>
import LangevinDemo from '../lecture5/components/LangevinDemo.vue'
</script>

# Langevin Dynamics: Why Add Noise?

$$
p(\bx)=\tfrac12\cN(\bmu_-,0.7^2\bI)+\tfrac12\cN(\bmu_+,0.7^2\bI),\qquad\bmu_\pm=(\pm1.5,0),\quad E(\bx)=-\log p(\bx).
$$

<LangevinDemo />

<div class="source"><a href="https://arxiv.org/abs/2510.21890">Lai C. H. et al. The Principles of Diffusion Models, 2025</a></div>

<!-- Exact score of an equally weighted two-component isotropic Gaussian mixture; no learned network. Step uses x <- x + eta/2 * score(x) + sqrt(eta) * epsilon with independent standard normal noise in both coordinates, matching the preceding formula. Start with Noise off and run: particles approach the two density modes. Turn Noise on (same initial particles and seed), run, and compare the x_1 histogram against its exact marginal. This finite unadjusted Langevin simulation is approximate; fixed nonzero eta generally biases the invariant distribution, and finite time/particles create further error. Contours are exact density level sets; arrow lengths are compressed for readability but directions are those of the score. Particles are never clipped or reflected; counts outside the visible field/histogram are disclosed. PDF compares deterministic runs after 300 steps. Each run is capped at 300 steps. Run pauses when leaving the slide, while coordinates and RNG state persist. -->

---
clicks: 0
id: outline-3
section: "Score Matching"
class:
---

# Outline

<div class="course-outline">
<div class="outline-item"><span>01</span><div>Langevin Dynamics</div></div>

<div class="outline-item current"><span>02</span><div>Score Matching<div class="outline-sub">Denoising Score Matching<br>Noise-Conditioned Score Network (NCSN)</div></div></div>

</div>

---
clicks: 0
id: generative-models-taxonomy
class: theorems
---

# Generative Models Taxonomy

<TaxonomyDiagram class="taxonomy" score-matching />

---
clicks: 1
id: score-function
class: theorems
---

# Score Function

<div class="block">

## What Did We Use from the EBM?

$$
\bs_{\btheta}(\bx)=\nabla_{\bx}\log\pt(\bx)=-\nabla_{\bx}E_{\btheta}(\bx)
$$

Langevin dynamics uses only this vector field: the **score function**.

</div>

<div class="block" v-click="1">

## Learn the Vector Field Directly

Fit a vector network $\bs_{\btheta}(\bx)\approx\nabla_{\bx}\log\pd(\bx)$, then sample:

$$
\bx_{l+1}=\bx_l+\frac\eta2\bs_{\btheta}(\bx_l)+\sqrt\eta\,\bepsilon_l,\qquad\bepsilon_l\sim\cN(0,\bI).
$$

A general vector network need not be the exact gradient of a scalar energy.

**How can we learn the score from data?**

</div>


<div class="source"><a href="https://yang-song.github.io/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

<!-- The first block is the exact score induced by a scalar EBM. In the second block, the parameterization changes to a free vector network approximating the data score; it is not asserted to equal the gradient of any model log-density. This closes the energy → Langevin argument and prepares the score-matching objective on the next slide. -->

---
clicks: 2
id: score-matching
class: theorems
---

# Score Matching

<img src="/figs/smld.jpg" alt="Score estimation and Langevin sampling" style="height: 270px; width: 100%; object-fit: contain;" />

<div class="block" v-click="1">

## Fisher Divergence

$$
\begin{aligned}
D_F(\pd,\pt)&=\frac12\bbE_{\pd}\big\|\nabla_{\bx}\log\pt(\bx)-\nabla_\bx\log\pd(\bx)\big\|_2^2\\
&=\frac12\bbE_{\pd}\big\|\bs_{\btheta}(\bx)-\nabla_\bx\log\pd(\bx)\big\|_2^2\rightarrow\min_{\btheta}
\end{aligned}
$$

</div>
<div v-click="2">

**Problem:** We don't know $\nabla_\bx\log\pd(\bx)$.

</div>


<div class="source"><a href="https://yang-song.github.io/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

---
clicks: 1
id: why-is-the-score-function-better-than-the-density
class: theorems
---

# Why Is the Score Function Better than the Density?

<div class="block">

## Freedom from Normalization Constants

Many distributions are defined only up to an unnormalized density $\hat p(\bx)$:

$$
\nabla_{\bx}\log p(\bx)=\nabla_{\bx}\log\hat p(\bx)-\underbrace{\nabla_{\bx}\log Z}_{=0}=\nabla_{\bx}\log\hat p(\bx)
$$

The score function bypasses the intractable constant $Z$ entirely!

</div>
<div class="block" v-click="1">

## A Complete Representation

The score $\bs(\bx)=\nabla_{\bx}\log p(\bx)$ determines $\log p(\bx)$ up to the additive constant $\log p(\bx_0)$:

$$
\log p(\bx)=\log p(\bx_0)+\int_0^1\bs(\bx_0+t(\bx-\bx_0))^\top(\bx-\bx_0)dt
$$

Modeling $\bs(\bx)$ is as expressive as modeling $p(\bx)$ itself, while often more tractable for generative modeling.

</div>


<div class="source"><a href="https://arxiv.org/abs/2510.21890">Lai C. H. et al. The Principles of Diffusion Models, 2025</a></div>

---
clicks: 0
id: outline-4
section: "Denoising Score Matching"
class:
---

# Outline

<div class="course-outline">
<div class="outline-item"><span>01</span><div>Langevin Dynamics</div></div>

<div class="outline-item current"><span>02</span><div>Score Matching<div class="outline-sub"><b>Denoising Score Matching</b><br>Noise-Conditioned Score Network (NCSN)</div></div></div>

</div>

---
clicks: 3
id: denoising-score-matching
class: theorems
---

# Denoising Score Matching

Let us perturb the original data $\bx\sim\pd(\bx)$ with Gaussian noise:

$$
\bx_{\sigma}=\bx+\sigma\cdot\bepsilon,\quad\bepsilon\sim\cN(0,\bI),\quad q(\bx_{\sigma}|\bx)=\cN(\bx,\sigma^2\cdot\bI)
$$

<div v-click="1">

$$
q(\bx_{\sigma})=\int q(\bx_{\sigma}|\bx)\pd(\bx)d\bx.
$$

</div>
<div class="block" v-click="2">

## Assumption

The solution to

$$
\frac12\bbE_{q(\bx_{\sigma})}\big\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\big\|_2^2\rightarrow\min_{\btheta}
$$

satisfies $\bs_{\btheta,\sigma}(\bx_{\sigma})\approx\bs_{\btheta,0}(\bx_0)=\bs_{\btheta}(\bx)$ if $\sigma$ is sufficiently small.

</div>
<div v-click="3">

- For small $\sigma$, the noisy-data score $\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})$ nearly matches the original-data score $\nabla_{\bx}\log\pd(\bx)$.
- The score function $\bs_{\btheta,\sigma}(\bx_{\sigma})$ is parameterized by $\sigma$.
- **Note:** We don't know $q(\bx_{\sigma})$, just as we don't know $\pd(\bx)$.

</div>


<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a></div>

---
clicks: 3
id: denoising-score-matching-2
class: theorems
---

# Denoising Score Matching

We cannot evaluate the marginal score $\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})$. The theorem lets us replace it in the training objective with the conditional score $\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)$.

<div class="block">

## Theorem

Under mild regularity conditions, the last term is independent of $\btheta$:

$$
\begin{aligned}
&\bbE_{q(\bx_{\sigma})}\big\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\big\|_2^2\\
&={\color{#8854c0}\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}}\big\|\bs_{\btheta,\sigma}(\bx_{\sigma})-{\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)}\big\|_2^2+\text{const}
\end{aligned}
$$

</div>
<div class="block" v-click="1">

## Gradient of the Noise Kernel

$$
\bx_{\sigma}=\bx+\sigma\cdot\bepsilon,\qquad q(\bx_{\sigma}|\bx)=\cN(\bx,\sigma^2\cdot\bI)
$$

<div v-click="2">

$$
\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)=-\frac{\bx_{\sigma}-\bx}{\sigma^2}=-\frac\bepsilon\sigma
$$

</div>
</div>
<div class="takeaway" v-click="3">

**Same minimizers, computable target:** train $\bs_{\btheta,\sigma}(\bx_{\sigma})$ against $-\bepsilon/\sigma$, which we know because we added the noise ourselves.

</div>


<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a></div>

---
clicks: 4
id: denoising-score-matching-3
class: theorems
---

# Denoising Score Matching: Before the Proof

<div class="block" style="margin: 10px 0;">

## 1. Start: Learn the Data Score

$$
\bbE_{\pd(\bx)}\left\|\bs_{\btheta}(\bx)-{\color{#8854c0}\nabla_\bx\log\pd(\bx)}\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
<div class="block" v-click="1" style="margin: 10px 0;">

## 2. Perturb the Data: Learn the Smoothed Score

Target: the unknown score of the noisy-data marginal $q(\bx_{\sigma})$.

$$
\bbE_{q(\bx_{\sigma})}\left\|\bs_{\btheta,\sigma}(\bx_\sigma)-{\color{#8854c0}\nabla_{\bx_\sigma}\log q(\bx_{\sigma})}\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
<div class="block" v-click="2" style="margin: 10px 0;">

## 3. Apply the Theorem: Same Minimizers, Known Target

$$
\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-{\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)}\right\|_2^2\rightarrow\min_{\btheta}
$$

<div v-click="3">

Sample $\bx_{\sigma}\sim q(\bx_{\sigma}|\bx)$ via $\bx_{\sigma}=\bx+\sigma\bepsilon$, $\bepsilon\sim\cN(0,\bI)$:

$$
\bbE_{\pd(\bx)}\bbE_{\bepsilon\sim\cN(0,\bI)}\left\|\bs_{\btheta,\sigma}(\bx+\sigma\cdot\bepsilon)-{\color{teal}\left(-\frac\bepsilon\sigma\right)}\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
</div>
<div class="takeaway" v-click="4">

## After Training: Sample with the Learned Score

$$
\bx_{l+1}=\bx_l+\frac\eta2\cdot\bs_{\btheta,\sigma}(\bx_l)+\sqrt\eta\cdot\bepsilon_l,\qquad\bepsilon_l\sim\cN(0,\bI).
$$

</div>

<div class="source"><a href="https://yang-song.github.io/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

---
clicks: 4
id: denoising-score-matching-4
class: theorems
---

# Denoising Score Matching

<div class="block">

## Theorem

Under mild regularity conditions, the last term is independent of $\btheta$:

$$
\bbE_{q(\bx_{\sigma})}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\right\|_2^2
=\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)\right\|_2^2+\text{const}.
$$

</div>
<div class="block" v-click="1">

## Proof

For any integrable $h$, marginalize the joint distribution:

$$
\bbE_{q(\bx_{\sigma})}h(\bx_{\sigma})
=\int\left({\color{#8854c0}\int q(\bx_{\sigma}|\bx)\pd(\bx)d\bx}\right)h(\bx_{\sigma})d\bx_{\sigma}
=\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}h(\bx_{\sigma}).
$$

<div v-click="2">

Expand the squared error:

$$ {1|all} {at:3}
\begin{gathered}
\bbE_{q(\bx_{\sigma})}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\right\|_2^2\\
=\bbE_{q(\bx_{\sigma})}\|\bs_{\btheta,\sigma}(\bx_{\sigma})\|_2^2
+\underbrace{\bbE_{q(\bx_{\sigma})}\|\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\|_2^2}_{C_1}
-2{\color{teal}\bbE_{q(\bx_{\sigma})}\left[\bs_{\btheta,\sigma}^\top(\bx_{\sigma})\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\right]}.
\end{gathered}
$$

</div>
<div v-click="3">

The score-norm term $C_1$ is independent of $\btheta$.

</div>
</div>

<div class="takeaway" v-click="4">

**Next:** rewrite the last cross term $-2\bbE_{q(\bx_{\sigma})}\left[\bs_{\btheta,\sigma}^\top(\bx_{\sigma})\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\right]$ using the conditional score.

</div>

<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a></div>

<!-- Compact proof, part 1. Assume the displayed expectations are finite and differentiation/integration may be interchanged. Marginalization applies to any integrable h, including the model squared norm. -->

---
clicks: 5
id: denoising-score-matching-5
class: theorems
---

# Denoising Score Matching

<div class="block">

## Theorem

Under mild regularity conditions, the last term is independent of $\btheta$:

$$
\bbE_{q(\bx_{\sigma})}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\right\|_2^2
=\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)\right\|_2^2+\text{const}.
$$

</div>
<div class="block" v-click="1">

## Proof (Continued)

Use marginalization and $\nabla q=q\,\nabla\log q$ to rewrite the cross term:

$$ {1|1-2|all} {at:2}
\begin{gathered}
{\color{#8854c0}\bbE_{q(\bx_{\sigma})}}\left[\bs_{\btheta,\sigma}^\top(\bx_{\sigma}){\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})}\right]
=\int\bs_{\btheta,\sigma}^\top(\bx_{\sigma}){\color{teal}\nabla_{\bx_{\sigma}}q(\bx_{\sigma})}d\bx_{\sigma}\\
=\int\bs_{\btheta,\sigma}^\top(\bx_{\sigma})\nabla_{\bx_{\sigma}}\left({\color{#8854c0}\int q(\bx_{\sigma}|\bx)\pd(\bx)d\bx}\right)d\bx_{\sigma}
=\int\int\pd(\bx)\bs_{\btheta,\sigma}^\top(\bx_{\sigma}){\color{teal}\nabla_{\bx_{\sigma}}q(\bx_{\sigma}|\bx)}\,d\bx\,d\bx_{\sigma}\\
={\color{#8854c0}\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}}\left[\bs_{\btheta,\sigma}^\top(\bx_{\sigma}){\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)}\right].
\end{gathered}
$$

<div v-click="4">

Substitute and complete the square:

$$ {1|all} {at:5}
\begin{gathered}
\bbE_{q(\bx_{\sigma})}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma})\right\|_2^2
={\color{#8854c0}\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}}\left[\|\bs_{\btheta,\sigma}(\bx_{\sigma})\|_2^2-2\bs_{\btheta,\sigma}^\top(\bx_{\sigma}){\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)}\right]+{\color{olive}C_1}\\
={\color{#8854c0}\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-{\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)}\right\|_2^2+{\color{olive}\text{const}}.
\end{gathered}
$$

</div>
</div>

<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a></div>

<!-- Compact proof, part 2, incorporates source frame 24. The last mixed-term equality uses grad q = q grad log q and Fubini. const = C_1 - E_joint ||grad log q(x_sigma | x)||^2, independent of theta. The theorem remains visible on both slides. -->

---
clicks: 5
id: denoising-score-matching-6
class: theorems
---

# What Does Denoising Score Matching Learn?

**Why the theorem works:** MSE learns the average conditional target.

<div class="block">

$$
\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
<div v-click="1">

The model sees only $\bx_\sigma$; the target also depends on $\bx$.<br>For each $\bx_\sigma$, the MSE-optimal prediction $\bs^*_\sigma(\bx_\sigma)$ is the average target:

$$
\bs^*_\sigma(\bx_\sigma)=\bbE_{q(\bx|\bx_\sigma)}\left[\nabla_{\bx_\sigma}\log q(\bx_\sigma|\bx)\right]
$$

</div>
<div class="block" v-click="2">

## From the Optimal Prediction to the Marginal Score

$$ {1|1-2|all} {at:3}
\begin{aligned}
\bs^*_\sigma(\bx_\sigma)&=\int\nabla_{\bx_\sigma}\log q(\bx_\sigma|\bx)\cdot{\color{#8854c0}\frac{q(\bx_\sigma|\bx)\pd(\bx)}{q(\bx_\sigma)}}d\bx\\
&=\frac{1}{q(\bx_\sigma)}\int\nabla_{\bx_\sigma}q(\bx_\sigma|\bx)\pd(\bx)d\bx\\
&=\frac{\nabla_{\bx_\sigma}{\color{#8854c0}\int q(\bx_\sigma|\bx)\pd(\bx)d\bx}}{q(\bx_\sigma)}=\nabla_{\bx_\sigma}\log q(\bx_\sigma).
\end{aligned}
$$

</div>
<div class="takeaway" v-click="5">

**Different conditional targets, one marginal score:** $\bs^*_\sigma(\bx_\sigma)=\nabla_{\bx_\sigma}\log q(\bx_\sigma)$.<br>
Variation around this average adds only a model-independent constant to the loss.

</div>


<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a></div>

<!--
Here s*_sigma denotes the MSE-optimal prediction over unrestricted functions, not an assertion that a finite neural network attains it. The trained network approximates this function. Read the derivation forward: expand the posterior average using Bayes, use q grad log q = grad q, then differentiate the marginal density under the integral.

Connection to the theorem: this identity becomes an alternative proof when combined with the MSE decomposition. Let T = grad_{x_sigma} log q(x_sigma | x), m(x_sigma) = E[T | x_sigma] = s*_sigma(x_sigma), and s = s_{theta,sigma}(x_sigma). Expectations below are over the joint p_data(x) q(x_sigma | x):

E ||s - T||^2 = E ||s - m||^2 + E ||T - m||^2.

The cross term vanishes because E[T - m | x_sigma] = 0. The left-hand side is DSM, the first term on the right is marginal score matching, and the remaining term is independent of theta. Thus L_SM = L_DSM + const with const = -E ||T - m||^2, exactly as in the theorem. This holds for any network, whether or not it can represent m exactly, under the same integrability and differentiation conditions.
-->

---
clicks: 3
id: tweedie-s-formula
class: theorems
---

# Tweedie's Formula: From Score to Predictions

For $\bx_\sigma=\bx+\sigma\bepsilon$, with independent $\bx\sim\pd$, $\bepsilon\sim\cN(0,\bI)$ and $\sigma>0$, the posterior-average identity gives:

$$
\nabla_{\bx_\sigma}\log q(\bx_\sigma)
=\bbE_{q(\bx|\bx_\sigma)}\left[\frac{\bx-\bx_\sigma}{\sigma^2}\right]
=\frac{\bbE_{q(\bx|\bx_\sigma)}[\bx]-\bx_\sigma}{\sigma^2}.
$$

<div class="block" v-click="1">

## Tweedie's Formula: Predict Clean Data

$$
\bbE_{q(\bx|\bx_\sigma)}[\bx]=\bx_\sigma+\sigma^2\nabla_{\bx_\sigma}\log q(\bx_\sigma).
$$

</div>
<div class="block" v-click="2">

## Predict the Added Noise

$$
\bbE[\bepsilon\mid\bx_\sigma]=-\sigma\nabla_{\bx_\sigma}\log q(\bx_\sigma).
$$

These are MSE-optimal conditional means, not necessarily the original $\bx$ and $\bepsilon$.

</div>
<div class="takeaway" v-click="3">

## Use the Trained Score Network

$$
\hat{\bx}=\bx_\sigma+\sigma^2\bs_{\btheta,\sigma}(\bx_\sigma),\qquad
\hat{\bepsilon}=-\sigma\bs_{\btheta,\sigma}(\bx_\sigma).
$$

**One score model predicts both clean data and noise**, approximating their conditional means.

</div>

<div class="source"><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3325056/">Efron B. Tweedie's Formula and Selection Bias, 2011</a></div>

<!-- Assume finite second moments. The identities use the true marginal score; replacing it by the trained score network gives approximate clean-data and noise predictions. The conditional means need not equal the particular clean sample or noise realization that produced the observation. -->

---
clicks: 3
id: from-conditional-scores-to-denoising
class: theorems interactive-slide
---

<script setup>
import TweedieDemo from './components/TweedieDemo.vue'
</script>

# From Conditional Scores to Denoising

Toy data: three equally likely clean points $\bx_i$, with $\bx_\sigma=\bx+\sigma\bepsilon$, $\bepsilon\sim\cN(0,\bI)$ and $\sigma=1$.

<TweedieDemo :stage="$clicks" />

<div class="source"><a href="http://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf">Vincent P. A Connection Between Score Matching and Denoising Autoencoders, 2010</a><br><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3325056/">Efron B. Tweedie's Formula and Selection Bias, 2011</a></div>

<!-- Original analytic toy example. The clean prior is uniform on three atoms; the Gaussian-corrupted marginal is smooth. At sigma = 1 the displayed conditional-score vectors end at the clean points, and the marginal-score vector ends at the posterior mean. Clicks: conditional scores → posterior weights → marginal score → Tweedie. The arrows are exact, not estimates from a trained model. Posterior weights follow Bayes: the equal prior masses 1/3 and Gaussian normalization constants cancel. The denoised estimate is the posterior-weighted mean of the clean points; its location between modes is a consequence of averaging. -->

---
clicks: 4
id: denoising-score-matching-7
class: theorems
---

# Denoising Score Matching: Method Overview

<div class="block" style="margin: 10px 0;">

## 1. Start: Learn the Data Score

$$
\bbE_{\pd(\bx)}\left\|\bs_{\btheta}(\bx)-{\color{#8854c0}\nabla_\bx\log\pd(\bx)}\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
<div class="block" v-click="1" style="margin: 10px 0;">

## 2. Perturb the Data: Learn the Smoothed Score

Target: the unknown score of the noisy-data marginal $q(\bx_{\sigma})$.

$$
\bbE_{q(\bx_{\sigma})}\left\|\bs_{\btheta,\sigma}(\bx_\sigma)-{\color{#8854c0}\nabla_{\bx_\sigma}\log q(\bx_{\sigma})}\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
<div class="block" v-click="2" style="margin: 10px 0;">

## 3. Apply the Theorem: Same Minimizers, Known Target

$$
\bbE_{\pd(\bx)}\bbE_{q(\bx_{\sigma}|\bx)}\left\|\bs_{\btheta,\sigma}(\bx_{\sigma})-{\color{teal}\nabla_{\bx_{\sigma}}\log q(\bx_{\sigma}|\bx)}\right\|_2^2\rightarrow\min_{\btheta}
$$

<div v-click="3">

Sample $\bx_{\sigma}\sim q(\bx_{\sigma}|\bx)$ via $\bx_{\sigma}=\bx+\sigma\bepsilon$, $\bepsilon\sim\cN(0,\bI)$:

$$
\bbE_{\pd(\bx)}\bbE_{\bepsilon\sim\cN(0,\bI)}\left\|\bs_{\btheta,\sigma}(\bx+\sigma\cdot\bepsilon)-{\color{teal}\left(-\frac\bepsilon\sigma\right)}\right\|_2^2\rightarrow\min_{\btheta}
$$

</div>
</div>
<div class="takeaway" v-click="4">

## After Training: Sample with the Learned Score

$$
\bx_{l+1}=\bx_l+\frac\eta2\cdot\bs_{\btheta,\sigma}(\bx_l)+\sqrt\eta\cdot\bepsilon_l,\qquad\bepsilon_l\sim\cN(0,\bI).
$$

</div>

<div class="source"><a href="https://yang-song.github.io/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

---
clicks: 0
id: outline-5
section: "Noise-Conditioned Score Network (NCSN)"
class:
---

# Outline

<div class="course-outline">
<div class="outline-item"><span>01</span><div>Langevin Dynamics</div></div>

<div class="outline-item current"><span>02</span><div>Score Matching<div class="outline-sub">Denoising Score Matching<br><b>Noise-Conditioned Score Network (NCSN)</b></div></div></div>

</div>

---
clicks: 0
id: denoising-score-matching-8
class: theorems
---

# Denoising Score Matching

$$
\bbE_{\pd(\bx)}\bbE_{\cN(0,\bI)}\left\|\bs_{\btheta,\sigma}(\bx+\sigma\bepsilon)+\frac\bepsilon\sigma\right\|_2^2\rightarrow\min_{\btheta}
$$

<div class="columns balanced">
<div>

$$
\bx_{l+1}=\bx_l+\frac\eta2\cdot\bs_{\btheta,\sigma}(\bx_l)+\sqrt\eta\cdot\bepsilon_l
$$

- For **small** $\sigma$, $\bs_{\btheta,\sigma}(\bx)$ becomes inaccurate and Langevin dynamics fails to traverse modes.
- For **large** $\sigma$, robustness in low-density regions is achieved, but the model learns a distribution that is overly corrupted.

</div>
<div>
<img src="/figs/pitfalls.jpg" alt="Inaccurate scores in low-density regions" style="height: 215px; width: 100%; object-fit: contain;" />
<img src="/figs/single_noise.jpg" alt="Score estimation at a single noise level" style="height: 180px; width: 100%; object-fit: contain;" />
</div>
</div>


<div class="source"><a href="https://yang-song.github.io/blog/2021/score/">Song Y. Generative Modeling by Estimating Gradients of the Data Distribution, blog post, 2021</a></div>

---
clicks: 1
id: noise-conditioned-score-network-ncsn
class: theorems
---

# Noise-Conditioned Score Network (NCSN)

- Specify a sequence of noise levels: $\sigma_1<\sigma_2<\dots<\sigma_T$.
- Perturb each data point with different noise levels: $\bx_t=\bx+\sigma_t\bepsilon$, so $\bx_t\sim q(\bx_t)$.
- Choose $\sigma_1,\sigma_T$ such that:

$$
q(\bx_1)\approx\pd(\bx),\qquad q(\bx_T)\approx\cN(0,\sigma_T^2\bI)
$$

<div v-click="1">
<img src="/figs/multi_scale.jpg" alt="Density at multiple noise scales" style="height: 145px; width: 100%; object-fit: contain;" />
<img src="/figs/duoduo.jpg" alt="Images corrupted with increasing Gaussian noise" style="height: 175px; width: 100%; object-fit: contain;" />
</div>


<div class="source"><a href="https://arxiv.org/abs/1907.05600">Song Y., Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019</a></div>

---
clicks: 3
id: noise-conditioned-score-network-ncsn-2
class: theorems
---

# Noise-Conditioned Score Network (NCSN)

Train the denoising score function $\bs_{\btheta,\sigma_t}(\bx_t)$ for each noise level $\sigma_t$ using a unified weighted objective:

$$
\sum_{t=1}^T{\color{#8854c0}\sigma_t^2}\bbE_{\pd(\bx)}\bbE_{q(\bx_t|\bx)}\left\|\bs_{\btheta,\sigma_t}(\bx_t)-\nabla_{\bx_t}\log q(\bx_t|\bx)\right\|_2^2\rightarrow\min_{\btheta}
$$

<div v-click="1">

The target is $-\bepsilon/\sigma_t$. The weight $\sigma_t^2$ compensates its scale:

$$
\sigma_t^2\left\|\bs_{\btheta,\sigma_t}(\bx_t)+\frac{\bepsilon}{\sigma_t}\right\|^2
=\left\|-\sigma_t\bs_{\btheta,\sigma_t}(\bx_t)-\bepsilon\right\|^2.
$$

</div>
<div class="block" v-click="2">

## Training

1. Sample $\bx_0\sim\pd(\bx)$, $t\sim U\{1,T\}$, $\bepsilon\sim\cN(0,\bI)$.
2. Compute noisy image $\bx_t=\bx_0+\sigma_t\bepsilon$.
3. Compute loss $\cL=\sigma_t^2\left\|\bs_{\btheta,\sigma_t}(\bx_t)+\frac\bepsilon{\sigma_t}\right\|^2$.
4. Update $\btheta$ via stochastic gradient descent.

</div>
<div v-click="3">

How do we sample from such a model?

</div>


<div class="source"><a href="https://arxiv.org/abs/1907.05600">Song Y., Ermon S. Generative Modeling by Estimating Gradients of the Data Distribution, 2019</a></div>

---
clicks: 2
id: noise-conditioned-score-network-ncsn-3
class: theorems
---

# Noise-Conditioned Score Network (NCSN)

**Inner loop ($l$):** run Langevin dynamics at fixed $\sigma_t$, targeting $q(\bx_t)$.<br>
**Outer loop ($t=T,\dots,1$):** lower the noise and reuse samples at the next level.

<div class="block" v-click="1">

## Sampling (Annealed Langevin Dynamics)

1. Sample $\bx_T^0\sim\cN(0,\sigma_T^2\bI)\approx q(\bx_T)$.
2. Update $\bx_t^l$ via $L$ steps of Langevin dynamics at each noise level $\sigma_t$:

   $$
   \bx_t^l=\bx_t^{l-1}+\frac{\eta_t}2\bs_{\btheta,\sigma_t}(\bx_t^{l-1})+\sqrt{\eta_t}\bepsilon_t^l.
   $$

3. Update $\bx_{t-1}^0:=\bx_t^L$ and proceed to $\sigma_{t-1}$ if $t>1$.

</div>
<div class="columns balanced" v-click="2">
<div>

## Why Gradually?

High noise helps explore different modes; lower noise restores detail. Nearby noise levels let us reuse samples instead of restarting.

</div>
<div>
<img src="/figs/ald.png" alt="Annealed Langevin dynamics across decreasing noise levels" style="height: 180px; width: 100%; object-fit: contain;" />
</div>
</div>


<div class="source"><a href="https://arxiv.org/abs/2006.09011">Song Y., Ermon S. Improved Techniques for Training Score-Based Generative Models, 2020</a></div>

---
clicks: 0
id: summary
class: summary
---

# Summary

- EBM energy gradients and Gaussian noise give approximate Langevin samples; minimizing energy alone finds modes.

- Score matching learns the score vector field directly by minimizing Fisher divergence.
- Denoising score matching makes the score objective estimable using corrupted samples and the known corruption kernel.
- Tweedie's formula converts the score into MSE-optimal clean-data and noise predictions.
- Noise-Conditioned Score Networks balance score losses with weights $\sigma_t^2$ and sample with annealed Langevin dynamics.
