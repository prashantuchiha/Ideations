# 11 — AI/ML Learning Curriculum (project-driven)

**Budget:** ~40% of 6–8 h/week ≈ **2.5–3 h/week**. Weekdays get 20–30-minute reading or video sessions. Weekends get one 1.5–2 h implementation block.
**Principle:** every topic is learned *because an experiment needs it next week*. Each unit ends in a small implementation committed to `learning/`.

Tiers: **E** = essential before starting · **W** = learn while developing · **A** = advanced, later.

## Core resources (used throughout) [K]
- *Dive into Deep Learning* (d2l.ai, free) for fundamentals with code.
- Andrej Karpathy's "Neural Networks: Zero to Hero" (YouTube) for backprop and Transformers from scratch.
- Hugging Face **Diffusion Models Course** and the Diffusers docs for practical diffusion.
- Lilian Weng, "What are Diffusion Models?" (blog) for the maths, clearly explained.
- *Understanding Deep Learning* (Simon Prince, 2023, free PDF), which has excellent diffusion, VAE and Transformer chapters.
- fast.ai Practical Deep Learning Part 2 ("from the foundations", including Stable Diffusion from scratch).
- 3Blue1Brown's "Essence of Linear Algebra" and "Neural Networks" series for intuition.

## Units

| # | Topic | Tier | Why it matters here | Key papers / resources | Mini-project (deliverable) | Feeds |
|---|---|---|---|---|---|---|
| 1 | Linear algebra refresher: vectors, matrix products, rank, SVD, cosine similarity | E | LoRA = low rank. Embeddings = cosine. | 3B1B, d2l ch.2 | Compress an image with SVD and plot error vs rank. Relate it to LoRA rank. | J1, J2 |
| 2 | Probability: Gaussians, KL, sampling, likelihood | E | Diffusion = Gaussian noising. VAE = KL. | Prince ch.2–3 | Sample and visualise 2-D Gaussians and mixtures. | 6–8 |
| 3 | Backprop, autograd, optimisers (SGD, Adam/AdamW), LR schedules | E | Every training run | Karpathy micrograd | Build micrograd. Train an MLP. Compare Adam vs SGD curves. | all |
| 4 | CNNs, ResNet, normalisation (Batch, Group, Layer) | E | U-Nets, detectors | He et al. 2016 | Small ResNet classifier on your own sketch thumbnails (pose class). | J3 |
| 5 | **U-Net** and image-to-image losses (BCE, Dice, perceptual, adversarial) | E | Line cleanup, segmentation, diffusion backbones | Ronneberger 2015; pix2pix (Isola 2017); Johnson 2016 perceptual loss | **J3 v0**: line-cleanup U-Net on synthetic pairs | J3 |
| 6 | Autoencoders, **VAEs**, latent spaces | E | Every latent diffusion model | Kingma & Welling 2013; Rombach 2022 §3 | Train a tiny VAE on 64² sketches. Interpolate in latent space. | S5 |
| 7 | **DDPM / DDIM**, noise schedules, ε- vs v-prediction | E | Core | Ho 2020; Song 2021 (DDIM); Nichol & Dhariwal 2021 | **S5**: tiny DDPM from scratch on 64² sketches | S5 |
| 8 | Attention, cross-attention, Transformers, ViT | E | Conditioning, DiTs, LLMs | Vaswani 2017; Dosovitskiy 2021; Karpathy nanoGPT | Implement cross-attention conditioning in your tiny DDPM (class label → text token). | S5 |
| 9 | **Latent diffusion**, CFG, conditioning paths | W | How SDXL/FLUX work | Rombach 2022; Ho & Salimans 2022 (CFG) | Rebuild an SD sampling loop in Diffusers *by hand* (VAE, text enc, U-Net, scheduler). | PoC |
| 10 | **ControlNet**, T2I-Adapter, IP-Adapter | W | Spatial and reference control | Zhang 2023; Mou 2023; Ye 2023 | Read the ControlNet zero-conv code. Run pose/depth ablations in the proof of concept. | PoC |
| 11 | **LoRA / PEFT**, DreamBooth | W | Character adapters | Hu 2021; Ruiz 2022; PEFT docs | Implement `LoRALinear` (doc 05). Then train J1 with PEFT and compare. | J1 |
| 12 | **Diffusion Transformers, flow matching**, rectified flow | W | FLUX.2, Z-Image, SANA | Peebles & Xie 2023 (DiT); Lipman 2023; Liu 2023 (rectified flow); Esser 2024 (SD3) | Convert the tiny DDPM to flow matching. Compare steps needed. | S1 |
| 13 | Efficient generation: SANA (linear attention, DC-AE), PixArt-Σ (weak-to-strong), distillation (LCM, ADD, Sprint) | W | Small-model track | Xie 2024 (SANA); Chen 2024 (PixArt-Σ); Luo 2023 (LCM) | Read SANA. Profile SANA 0.6B vs SDXL (research lane). | S1, S4 |
| 14 | Image embeddings, **contrastive learning** (SimCLR, CLIP, DINOv2, SupCon) | W | Identity verifier, dedupe | Chen 2020; Radford 2021; Oquab 2023; Khosla 2020 | **J2**: identity verifier | J2 |
| 15 | Pose, depth, segmentation models | W | Conditioning and tutor | Depth Anything V2 (Yang 2024); SAM 2 (Ravi 2024); RTMPose | Evaluate pose estimators on 30 of your stylised drawings. | Tutor |
| 16 | Colour science: sRGB vs linear, OKLab, ΔE | W | Palette lock, QA | Björn Ottosson's OKLab post | Palette extractor + ΔE checker | QA |
| 17 | Mixed precision, quantisation (int8, fp8, NF4, GGUF), memory profiling | W | 4–8 GB constraint | bitsandbytes / Diffusers memory docs | VRAM profile table for your GPU (doc 10) | doc 10 |
| 18 | Evaluation: FID/KID/CLIP-score limits, human eval design, A/B testing | W | Proof of concept and benchmark | Heusel 2017; Jayasumana 2024 (CMMD) | Build the scoring sheet and blind-A/B tool. | PoC |
| 19 | Comic-specific: Magi, DiffSensei, MangaNinja, MangaDiT, ColorFlow, MangaFlow | W | Architecture ideas | doc 02 | One-page summary each in `docs/notes/` | design |
| 20 | Preference optimisation (DPO, Diffusion-DPO) | A | Align to your taste | Rafailov 2023; Wallace 2023 | After 500+ A/B choices | later |
| 21 | Knowledge distillation, pruning, QAT | A | Shrinking models | Hinton 2015 | **S4** student model | S4 |
| 22 | LLM SFT / QLoRA, structured output | A | Shot-list model | Dettmers 2023 (QLoRA) | W3 | W3 |
| 23 | GANs (as history and as pix2pix discriminators) | A | Sharp line outputs | Goodfellow 2014; Isola 2017 | Add a PatchGAN to J3 and compare. | J3 |

**Paper-reading method (20–30 min sessions):** read the abstract, then the figures, then the method section. Write 5 bullets: problem, key idea, what's trained, cost, what we'd steal. Store in `docs/notes/`.

**Order for the first 10 weeks:** 1 → 3 → 2 → 4 → 5 (J3 v0) → 6 → 7 (S5) → 9 → 10 → 11. Units 1–4 can be partly skimmed given your existing ML background. Spend the saved time on 5–7.
