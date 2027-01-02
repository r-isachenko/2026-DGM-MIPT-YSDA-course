# Deep Generative Models course, MIPT&YSDA, 2026

## Description
This course provides a deep dive into the theoretical foundations and practical applications of Deep Generative Models (DGM). While the primary focus is on Computer Vision, the principles covered are universal across modern AI.

We bridge the gap between rigorous mathematical theory and state-of-the-art implementation. The curriculum is organized into six major pillars:

- Likelihood-based Models: Autoregressive models (ImageGPT) and Normalizing Flows (Linear NF, Gaussian Autoregressive NF, RealNVP).

- Latent Variable Models: Variational Autoencoders (VAE) via the ELBO, amortized inference, and discrete extensions (VQ-VAE).

- Adversarial Learning: Generative Adversarial Networks (GAN), Wasserstein geometry (WGAN), and likelihood-free evaluation protocols (FID, Precision-Recall, CLIP Score).

- Score-based and Diffusion Models: from Langevin dynamics, score matching, and NCSN to DDPM and classifier / classifier-free guidance.

- Continuous-Time Formulations: Continuous-Time Normalizing Flows, SDE/ODE perspectives on diffusion (VP-SDE / VE-SDE), probability flow ODE, reverse SDE, and Flow Matching (conditional, one-sided, and two-sided).

- Discrete Diffusion: forward and reverse discrete processes, absorbing diffusion, and continuous-time masked diffusion language models.

Special attention is given to the key properties of different generative model families, the connections between them, their theoretical foundations, and standard evaluation protocols.

The goal of the course is to provide a solid introduction to state-of-the-art deep generative modeling methods used in practice and research.

The course is supported by seminars and hands-on assignments that help build intuition through implementation and experiments.

## Contact the author to join the course or for any other questions :)

- **telegram:** [@roman_isachenko](https://t.me/roman_isachenko)
- **e-mail:** roman.isachenko@phystech.edu

## Materials

[Slidev sources and fully revealed PDFs](lectures/README.md) are available for Lectures 1–14. Each PDF contains one page per slide, with all content visible.

| # | Date | Description | Slides |
|---|---|---|---|
| 1 | September, 17 | <b>Lecture 1:</b><ul><li>Introduction and Logistics</li><li>Generative Models Overview</li><li>Generative Modeling Framework<ul><li>Course Tricks</li><li>Problem Statement</li><li>Divergence Minimization Framework</li></ul></li><li>Autoregressive Models (ImageGPT)</li></ul> | [PDF](lectures/lecture1/Lecture1.pdf) |
|  |  | <b>Seminar 1:</b> Introduction. Maximum likelihood estimation. Histograms. Bayes theorem. PixelCNN. VAR. | [Part 1: MLE](seminars/seminar1/seminar1_Part1.ipynb) · [Part 2: PixelCNN](seminars/seminar1/seminar1_Part2_PixelCNN.ipynb) · [Part 3: VAR](seminars/seminar1/seminar1_Part3_VAR.ipynb) <a href="https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar1/seminar1_Part2_PixelCNN.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a> |
| 2 | September, 24 | <b>Lecture 2:</b><ul><li>Normalizing Flows (NF)</li><li>NF Examples<ul><li>Linear NF</li><li>Gaussian Autoregressive NF</li><li>Blockwise Flows (RealNVP / TarFlow)</li></ul></li><li>Latent Variable Models (LVM)</li></ul> | [PDF](lectures/lecture2/Lecture2.pdf) |
|  |  | <b>Seminar 2:</b> Planar and Radial Flows. Forward vs Reverse KL. | [overview](seminars/seminar2/seminar2.ipynb) · [Planar Flow](seminars/seminar2/seminar2_planar_flow.ipynb) · [RealNVP](seminars/seminar2/seminar2_real_nvp.ipynb) |
| 3 | October, 1 | <b>Lecture 3:</b><ul><li>Latent Variable Models (LVM) (continued)</li><li>Variational Evidence Lower Bound (ELBO)</li><li>Amortized Inference</li><li>ELBO Gradients, Reparametrization Trick</li><li>Variational Autoencoder (VAE)</li></ul> | [PDF](lectures/lecture3/Lecture3.pdf) |
|  |  | <b>Seminar 3:</b> VAE: Implementation hints. Vanilla 2D VAE coding. VAE on Binarized MNIST visualization. Posterior collapse. Beta VAE on MNIST. | [notebook](seminars/seminar3/seminar3_vae.ipynb) |
| 4 | October, 8 | <b>Lecture 4:</b><ul><li>ELBO Surgery and Optimal VAE Prior</li><li>Discrete Latent VAEs<ul><li>Discrete VAE Latent Representations</li><li>Vector Quantized VAE (VQ-VAE)</li></ul></li><li>Likelihood-Free Learning</li></ul> | [PDF](lectures/lecture4/Lecture4.pdf) |
|  |  | <b>Seminar 4:</b> Vanilla GAN in 1D and 2D. Mode collapse and vanishing gradients. Non-saturating GAN. Wasserstein GAN (WGAN) and WGAN-GP. | [notebook](seminars/seminar4/seminar4_wgan.ipynb) |
| 5 | October, 15 | <b>Lecture 5:</b><ul><li>Generative Adversarial Networks (GAN)</li><li>Wasserstein Distance</li><li>Wasserstein GAN (WGAN)</li><li>Evaluation of Likelihood-Free Models<ul><li>Frechet Inception Distance (FID)</li><li>Precision-Recall</li><li>CLIP Score</li><li>Human Eval</li></ul></li></ul> | [PDF](lectures/lecture5/Lecture5.pdf) |
|  |  | <b>Seminar 5:</b> Progressive Growing GAN. StyleGAN: mapping network, noise injection, AdaIN, style mixing and interpolation. | [notebook](seminars/seminar5/seminar5_stylegan.ipynb) |
| 6 | October, 22 | <b>Lecture 6:</b><ul><li>Langevin Dynamics</li><li>Score Matching<ul><li>Denoising Score Matching</li><li>Noise-Conditioned Score Network (NCSN)</li></ul></li></ul> | [PDF](lectures/lecture6/Lecture6.pdf) |
|  |  | <b>Seminar 6:</b> Score matching and Langevin dynamics. Noise-Conditioned Score Network (NCSN). A simple denoising model on MNIST. | [Overview](seminars/seminar6/seminar6.ipynb) · [NCSN](seminars/seminar6/ncsn.ipynb) · [Denoising model](seminars/seminar6/denoising_model.ipynb) |
| 7 | October, 29 | <b>Lecture 7:</b><ul><li>Forward Gaussian Diffusion Process</li><li>Reverse Gaussian Diffusion Process</li><li>Gaussian Diffusion Model as VAE</li><li>Diffusion ELBO Derivation</li></ul> | [PDF](lectures/lecture7/Lecture7.pdf) |
|  |  | <b>Seminar 7:</b> DDPM and DDIM. Forward diffusion, variational interpretation and ELBO. Train a DDPM on MNIST from scratch; compare DDPM and DDIM sampling, speed and trajectories. Class-conditional generation and classifier-free guidance: control and diversity. | [Theory](seminars/seminar7/seminar7.ipynb) · [MNIST practice](seminars/seminar7/seminar7_ddpm_mnist.ipynb) · [Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar7/seminar7_ddpm_mnist.ipynb) |
| 8 | November, 5 | <b>Lecture 8:</b><ul><li>Diffusion Parameterizations</li><li>Denoising Diffusion Probabilistic Model (DDPM)</li><li>From DDPM to DDIM</li><li>Model Guidance<ul><li>Classifier Guidance</li><li>Classifier-Free Guidance</li></ul></li></ul> | [PDF](lectures/lecture8/Lecture8.pdf) |
|  |  | <b>Seminar 8:</b> Classifier and classifier-free guidance. CLIP, GLIDE, DALL-E 2 and Imagen. Experiments: guidance vector fields and contrastive similarity temperature. | [Notebook](seminars/seminar8/seminar8.ipynb) · [Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar8/seminar8.ipynb) · [MNIST guidance lab](seminars/seminar8/seminar8_mnist_guidance.ipynb) · [Lab in Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar8/seminar8_mnist_guidance.ipynb) |
| 9 | November, 12 | <b>Lecture 9:</b><ul><li>Continuous-Time Normalizing Flows (CNF)</li><li>Continuity Equation for CNF Log-Likelihood</li><li>SDE Basics</li></ul> | [PDF](lectures/lecture9/Lecture9.pdf) |
|  |  | <b>Seminar 9:</b> Stable Diffusion from 1.5 to SDXL and SD3.5. Text conditioning, MMDiT, rectified flow and few-step distillation. Compare SDXL-Turbo at 1, 2 and 4 steps. | [Notebook](seminars/seminar9/seminar9.ipynb) · [Open in Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar9/seminar9.ipynb) |
| 10 | November, 19 | <b>Lecture 10:</b><ul><li>Diffusion and Score Matching SDEs (VP-SDE / VE-SDE)</li><li>Probability Flow ODE</li><li>Reverse SDE</li><li>Score-Based Generative Models Through SDEs</li></ul> | [PDF](lectures/lecture10/Lecture10.pdf) |
|  |  | <b>Seminar 10:</b> Personalization and control: LoRA, DreamBooth, B-LoRA, ZipLoRA, ControlNet and IP-Adapter. Training objectives and original architecture diagrams. CPU adapter mechanics and Colab experiments with spatial and image conditioning. | [Notebook](seminars/seminar10/seminar10.ipynb) · [Open in Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar10/seminar10.ipynb) |
| 11 | November, 26 | <b>Lecture 11:</b><ul><li>Flow Matching (FM)</li><li>Conditional Flow Matching (CFM)<ul><li>CFM Objective</li><li>Conditional Probability Paths</li></ul></li><li>One-Sided Conditioning</li></ul> | [PDF](lectures/lecture11/Lecture11.pdf) |
|  |  | <b>Seminar 11:</b> Fast image generation and editing. Turbo, Lightning, LCM, FLUX.1, FLUX.1 Kontext and Nano Banana. | [Notebook](seminars/seminar11/seminar11.ipynb) · [Open in Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar11/seminar11.ipynb) · [HTML slides](seminars/seminar11/seminar11.slides.html) · [Download HTML](https://github.com/r-isachenko/2026-DGM-MIPT-YSDA-course/raw/refs/heads/main/seminars/seminar11/seminar11.slides.html) |
| 12 | December, 3 | <b>Lecture 12:</b><ul><li>Flow Matching<ul><li>Two-Sided Conditioning</li><li>Link between Flow Matching and Score-Based Models</li></ul></li><li>Discrete Diffusion<ul><li>Forward Discrete Process</li><li>Reverse Diffusion Process</li></ul></li></ul> | [PDF](lectures/lecture12/Lecture12.pdf) |
|  |  | <b>Seminar 12:</b> Video diffusion models. Video LDM, AnimateDiff, causal 3D VAEs, video transformers and streaming. For offline playback, keep the <code>assets/videos</code> folder next to the HTML file. | [Notebook](seminars/seminar12/seminar12.ipynb) · [Open in Colab](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/seminars/seminar12/seminar12.ipynb) · [HTML slides](seminars/seminar12/seminar12.slides.html) · [Seminar folder](seminars/seminar12) · [Video sources](seminars/seminar12/assets/videos/sources.json) |
| 13 | December, 10 | <b>Lecture 13:</b><ul><li>Discrete Diffusion<ul><li>From Token to Sequence</li><li>Absorbing Diffusion</li><li>Block Diffusion</li><li>Training and Sampling in Masked Diffusion Language Models</li></ul></li></ul> | [PDF](lectures/lecture13/Lecture13.pdf) |
|  |  | <b>Seminar 13:</b> Final course recap (64 slides). Autoregressive models, normalizing flows, VAEs, GANs, diffusion, flow matching, image editing and video generation. Download the HTML for offline playback of all seven videos. Press **N** for speaker notes. | [Notebook](seminars/seminar13/seminar13.ipynb) · [HTML slides](seminars/seminar13/seminar13.slides.html) · [Download HTML](https://github.com/r-isachenko/2026-DGM-MIPT-YSDA-course/raw/refs/heads/main/seminars/seminar13/seminar13.slides.html) · [Teaching notes (55-slide edition)](seminars/seminar13/seminar13_script.md) |
| 14 | December, 17 | <b>Lecture 14:</b><ul><li>Diffusion Model Distillation<ul><li>Distilling the Sampler</li><li>Consistency Models</li><li>Distribution Matching</li></ul></li><li>Course Overview</li></ul> | [PDF](lectures/lecture14/Lecture14.pdf) |
|  |  | <b>Seminar 14:</b> Materials not posted. <!-- The Final Recap --> | — |

## Homeworks


| Homework | Date | Deadline | Description | Link |
|---------|------|-------------|--------|-------|
| 1 | September, 26 | October, 11 | <ol><li>Theory (f-divergence, curse of dimensionality, NF expressivity).</li><li>ImageGPT on MNIST</li><li>Any-order ImageGPT on MNIST</li><li>TarFlow on MNIST</li></ol> | [![Open In Github](https://img.shields.io/static/v1.svg?logo=github&label=Repo&message=Open%20in%20Github&color=lightgrey)](homeworks/hw1.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/homeworks/hw1.ipynb) |
| 2 | October, 12 | October, 27 | <ol><li>Theory (Gaussian VAE, ELBO surgery, VAE gradients).</li><li>ViT VAE on CIFAR10.</li><li>ViT VQ-VAE on CIFAR10.</li></ol> | [![Open In Github](https://img.shields.io/static/v1.svg?logo=github&label=Repo&message=Open%20in%20Github&color=lightgrey)](homeworks/hw2.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/homeworks/hw2.ipynb) |
| 3 | October, 28 | November, 12 | <ol><li>Theory (Conjugate functions, FID for Normal distributions, Implicit score matching).</li><li>VQGAN for CIFAR 10.</li><li>NCSN on CIFAR 10.</li></ol> | [![Open In Github](https://img.shields.io/static/v1.svg?logo=github&label=Repo&message=Open%20in%20Github&color=lightgrey)](homeworks/hw3.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/homeworks/hw3.ipynb) |
| 4 | November, 13 | November, 28 | <ol><li> Theory (Conditioned reverse distribution, Gaussian diffusion, Log-density change along a flow).</li><li>DDPM on CIFAR10 with guidance.</li><li>Predictor-Corrector and DDIM samplers</li></ol></ol> | [![Open In Github](https://img.shields.io/static/v1.svg?logo=github&label=Repo&message=Open%20in%20Github&color=lightgrey)](homeworks/hw4.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/homeworks/hw4.ipynb) |
| 5 | November, 29 | December, 14 | <ol><li>Theory (Linear vector fields, DDPM as SDE discretization, Covariance of the forward SDE)</li><li>Flow matching on CIFAR10 using DiT.</li><li>Rectified flow.</li><li>Flow matching with OT coupling.</li></ol> | [![Open In Github](https://img.shields.io/static/v1.svg?logo=github&label=Repo&message=Open%20in%20Github&color=lightgrey)](homeworks/hw5.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/homeworks/hw5.ipynb) |
| 6 |  December, 15 | December, 22 |  |  [![Open In Github](https://img.shields.io/static/v1.svg?logo=github&label=Repo&message=Open%20in%20Github&color=lightgrey)](homeworks/hw6.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/r-isachenko/2026-DGM-MIPT-YSDA-course/blob/main/homeworks/hw6.ipynb) |

## Game rules
- 6 homeworks each of 15 points = **90 points**
- oral cozy exam = **30 points**
- maximum points: 90 + 30 = **120 points**
### Final grade: `min(floor(#points/10), 10)`

## Prerequisities
- **Math**: probability theory, basic statistics, and multivariate calculus
- **ML**: fundamentals of machine learning and deep learning
- **Programming**: confident Python; ability to read and modify research-style code.
- **Tools**: PyTorch / basic GPU workflow is a plus.
- **Optional**: information theory basics (entropy, KL divergence),
- **Optional**: familiarity with numerical ODE/SDE concepts at a “black-box usage” level.

## Previous episodes
- [2026, spring, AIMasters](https://github.com/r-isachenko/2026-DGM-AIMasters-course)
- [2025, autumn, MIPT+YSDA](https://github.com/r-isachenko/2025-DGM-MIPT-YSDA-course)
- [2025, spring, AIMasters](https://github.com/r-isachenko/2025-DGM-AIMasters-course)
- [2024, autumn, MIPT+YSDA](https://github.com/r-isachenko/2024-DGM-MIPT-YSDA-course)
- [2024, spring, AIMasters](https://github.com/r-isachenko/2024-DGM-AIMasters-course)
- [2023, autumn, MIPT](https://github.com/r-isachenko/2023-DGM-MIPT-course)
- [2022-2023, autumn-spring, MIPT](https://github.com/r-isachenko/2022-2023-DGM-MIPT-course)
- [2022, autumn, AIMasters](https://github.com/r-isachenko/2022-2023-DGM-AIMasters-course)
- [2022, spring, OzonMasters](https://github.com/r-isachenko/2022-DGM-Ozon-course)
- [2021, autumn, MIPT](https://github.com/r-isachenko/2021-DGM-MIPT-course)
- [2021, spring, OzonMasters](https://github.com/r-isachenko/2021-DGM-Ozon-course)
- [2020, autumn, MIPT](https://github.com/r-isachenko/2020-DGM-MIPT-course)

