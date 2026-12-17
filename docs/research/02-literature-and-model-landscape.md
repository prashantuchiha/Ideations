# 02 — Literature Review and Model Landscape

*Research pass 1, December 2026. Labels: [V] verified · [P] published claim · [K] background knowledge, not re-checked · [E] estimate · [U] unverified or conflicting.*

> **Licence rule used throughout.** "Production lane" = weights *and* outputs usable for future
> commercial publication. "Research lane" = learning and experiments only. Anything [U] is research
> lane until the official licence text has been read.

---

## Part A — Comic-specific research

### A1. Manga109 and Manga109-s (dataset)
- **Source:** <https://manga109.github.io/manga109-project-website/en/> · HF: `hal-utokyo/Manga109`, `hal-utokyo/Manga109-s` · paper arXiv:2005.04425 (2020).
- **Content:** 109 Japanese manga volumes with annotations (panels, text, faces, bodies) [K]. Manga109-s is the **87-volume subset approved for commercial use** [V].
- **Licence [V]:**
  - Full Manga109 is academic and non-commercial only.
  - Manga109-s permits commercial use of *results of ML experiments, including pre-trained models*, on two conditions: no redistribution of the data, and published results must clearly state Manga109-s was used. Access is gated behind an application form.
  - Contains decades-old works that may include content that does not meet current standards.
- **Relevance:** **High** for panel, balloon and character *detectors*, layout priors, B/W line-art priors and learning exercises. **Low** for your colour manhwa style.
- **Limitation:** Japanese B/W right-to-left page layout ≠ Korean colour vertical scroll.

### A2. MAGI / Magiv2 / Magiv3 — "The Manga Whisperer" family (Oxford VGG)
- **Sources:** CVPR 2024 (arXiv:2401.10224), ACCV 2024 "Tails Tell Tales" (arXiv:2408.00298), ICCV 2025 "From Panels to Prose" (arXiv:2503.23344). Code at `github.com/ragavsachdeva/magi`, weights at `huggingface.co/ragavsachdeva/magiv2`.
- **Problem:** detects panels, text and characters and links them (speaker diarisation, character clustering) to produce transcripts. Magiv2 adds chapter-wide named characters [V]. The ICCV 2025 supplement reports Magiv3 has much higher character-detection precision than v2 [V].
- **Architecture:** framed as a *graph generation* problem over detected boxes [V]. Detection transformer-style backbone [K/U].
- **Licence [V]:** the HF card says "unrestricted use in personal, research, non-commercial and not-for-profit endeavours" → **research lane**.
- **Relevance:** **Medium.** Useful for analysing comics, building a data pipeline, and as an architecture to learn from (detection + association). Not for the production lane.

### A3. DiffSensei (CVPR 2025)
- **Source:** arXiv:2412.07589. Code at `github.com/jianzongwu/DiffSensei`, dataset `huggingface.co/datasets/jianzongwu/MangaZero`.
- **Problem:** customised manga generation with multiple characters and controllable layout.
- **Architecture [V/P]:** diffusion image generator + a multimodal LLM acting as a "text-compatible identity adapter". It adjusts character features to panel-specific text cues, using masked cross-attention to place characters in layout boxes.
- **Dataset [V]:** **MangaZero**, 43,264 B/W Japanese manga pages and 427,147 annotated panels.
- **Licence [V, Dec 2026 pass 2]:** the code repo has **no licence file**, so default copyright applies and no use is granted. MangaZero's HF card says MIT for the *annotations*, but the images are *not* distributed ("for license issues, we cannot directly share the images"). The dataset provides MangaDex URLs only. Base: SDXL + IP-Adapter + SEED-X MLLM (per README). → **Research reading only.**
- **Hardware:** an MLLM plus an SDXL-class diffusion model. Expect ≥24 GB for comfortable inference [E/U].
- **Relevance:** **High as research** (the clearest published design for multi-character identity in panels). **Low as a production dependency** (B/W manga, unclear licence, heavy).

### A4. Manga Generation via Layout-controllable Diffusion (Meituan, 2024)
- **Source:** arXiv:2412.19303. Builds the **Manga109Story** dataset for text-to-manga [V].
- **Relevance:** **Medium.** A reference design for layout-conditioned panel generation. Dataset derived from Manga109, so licence terms inherit.

### A5. MangaFlow (May 2026)
- **Source:** arXiv:2605.28173 (posted 27 May 2026, University of Tokyo authors) [V].
- **Problem:** an end-to-end *agentic* story→manga framework. Stages are planning, scene segmentation, character grounding, layout construction, panel rendering, page composition and lettering [V].
- **Key ideas [V]:** "story section memory" and explicit layout control. Introduces **MangaGen-MetaBench** (layout controllability, consistency, quality, lettering).
- **Results [P]:** better layout adherence and cross-panel consistency than direct-generation baselines. Exact numbers not checked.
- **Code / licence:** [U].
- **Relevance:** **High for architecture.** It independently converges on the same decomposition this plan uses. Its benchmark design is worth borrowing for [doc 18-style evaluation](14-poc-plan.md).

### A6. MangaNinja (CVPR 2025)
- **Source:** arXiv:2501.08332. Code at `github.com/ali-vilab/MangaNinjia` (note the spelling).
- **Problem:** reference-based **line-art colourisation** that follows the reference precisely [V].
- **Architecture [V/P]:** diffusion-based. A *patch-shuffling* module forces correspondence learning between reference and target line art, and *point-driven control* gives user-specified colour matching. Built on a Stable Diffusion 1.5 dual-branch design [K/U].
- **Licence [V, pass 2]:** code is **CC BY-NC 4.0** (non-commercial). Weights repo not read, presumably the same. Built on **SD1.5** + lineart ControlNet + CLIP-L (per README). → **Research lane.**
- **Relevance:** **High** for Mode D (colouring). The point-control idea fits a human-in-the-loop UI well.

### A7. MangaDiT (Aug 2025)
- **Source:** arXiv:2508.09709 [V].
- **Problem:** reference-guided line-art colourisation with *hierarchical attention* and dynamic attention weighting in a DiT. Trained with **LoRA** fine-tuning [V]. Evaluated on two benchmarks: small-motion and large pose change [V/P].
- **Relevance:** **High as a training recipe template.** "Take a DiT base and LoRA-train a colourisation behaviour" is exactly the adaptation pattern you can afford.
- **Code / licence:** [U].

### A8. ColorFlow (TencentARC, Dec 2024) and Cobra (SIGGRAPH 2025)
- **ColorFlow** (arXiv:2412.11815) does *retrieval-augmented sequence* colourisation, finding prior colour panels of the same character [V]. Weights released, including a Sketch_Shading model [V]. **Licence [V, pass 2]:** GitHub LICENSE = Tencent *Academic Software Licence*, "for academic non-commercial use only", covering code and weights. (The HF tag says MIT, which conflicts, so the stricter text governs.) Fine-tuned from PixArt-α. → **Research lane.**
- **Cobra** (arXiv:2504.12240) does efficient line-art colourisation using **200+ references** [V]. Weights on HF `JunhaoZhuang/Cobra`. **Licence [V, pass 2]: Apache-2.0 for code and weights.** Fine-tuned from PixArt-α (OpenRAIL++-M, whose use restrictions likely carry over). → **Production candidate**, the only reference colouriser found with a permissive licence.
- **Relevance:** **High.** "Retrieve previous panels of this character and colour consistently" is precisely the chapter-scale problem.

### A9. StoryDiffusion (NeurIPS 2024 spotlight)
- **Source:** arXiv:2405.01434. Code at `github.com/HVision-NKU/StoryDiffusion`.
- **Architecture [V]:** **Consistent Self-Attention**, a *training-free* module that shares self-attention keys and values across images in a batch. Plug-in for SD1.5 and SDXL models.
- **Licence [V, pass 2]:** code Apache-2.0. Uses your base model's weights (no own weights).
- **Relevance:** **Medium.** Good for quick storyboard variants. Batch-coupled consistency doesn't scale to a 1,000-panel series. It is a learning exercise in attention manipulation.

### A10. Multi-character identity: CharCom, StoryMaker, IR-Diffusion and others
- **CharCom** (MMAsia '25, arXiv:2510.10135) gives each character an independently trained **rank-4 identity adapter**, composed at inference on a frozen backbone [V]. Code [U]. **Directly relevant**: it is the "per-character LoRA + composition" design formalised.
- **StoryMaker** (arXiv:2409.12576) targets face, clothing, hair and body consistency. Code and weights available [V]. Licence and InsightFace dependency [U].
- IR-Diffusion, Storynizor and IdentityStory are other multi-subject approaches. Code status [U].

### A11. Qwen-Image-Layered (Dec 2025)
- **Source:** arXiv:2512.15603. `github.com/QwenLM/Qwen-Image-Layered`, `huggingface.co/Qwen/Qwen-Image-Layered`.
- **Problem [V]:** decomposes one RGB image into a variable number of **semantically separated RGBA layers** (2–8+, recursive). The demo exports **PSD**. Recommended resolution is 640.
- **Licence [V]:** Apache-2.0 (official card).
- **Relevance:** **High** for your "editable layers instead of a flat image" requirement. Size about 20B-class [U], so it belongs on a cloud or 24 GB tier.

---

## Part B — Base image-generation models

| Model | Released | Architecture | Params | Licence (Dec 2026) | Lane | Local VRAM (inference) | Notes |
|---|---|---|---|---|---|---|---|
| **SD 1.5** | 2022 | Latent U-Net, CLIP-L text | ~0.86B U-Net [K] | CreativeML OpenRAIL-M [K] | Production* | 4 GB workable [K] | Huge ControlNet ecosystem. Aging quality. *Check each fine-tune's licence. |
| **SDXL base** | 2023 | Latent U-Net, dual CLIP | **2.6B U-Net** [V via PixArt-Σ paper] | CreativeML OpenRAIL++-M [K] | Production* | 6–8 GB with fp16/offload [K/E] | Best ControlNet and LoRA tooling. |
| Illustrious-XL (v1.0 / v2.0) | 2024–25 | SDXL fine-tune (Danbooru-trained) | 2.6B | Early release: Fair AI Public License (share-alike, discourages monetisation) [V]. v1.0 card tag `sdxl-license`, v2.0 tag `creativeml-openrail-m`, **with no licence text or file on either card** [V, pass 2] | **Research** until a written licence exists | as SDXL | Strongest anime SDXL family. Licence ambiguity + Danbooru provenance. |
| NoobAI-XL | 2024–25 | Illustrious fine-tune | 2.6B | **Prohibits any commercialisation incl. generated products** [V] | **Research only** | as SDXL | |
| **Animagine XL 4.0** | 2025 | SDXL fine-tune | 2.6B | **CreativeML OpenRAIL++-M "without any modifications or additional restrictions"** [V, pass 2] | **Production** | as SDXL | Danbooru provenance (ethical caveat, doc 04). The baseline candidate for Variant A. |
| **PixArt-Σ** | 2024 (ECCV) | DiT, T5 text, weak-to-strong | **0.6B** [V] | **CreativeML OpenRAIL++-M** (same licence as SDXL) [V, pass 2]. The card's "intended for research purposes only" is boilerplate that also appears on the SDXL card; the licence text governs [V] | **Production candidate** (use restrictions apply) | ~8 GB incl. T5 offload; 4 GB with cached text embeddings [E] | Claims SDXL-competitive at 0.6B [P]. **The best sub-600M production-lane base found.** |
| **SANA / SANA-1.5 / Sprint** | 2024–25 | Linear-attention DiT, 32× DC-AE, Gemma-2-2B text encoder [V] | **0.6B, 1.6B** [V] | **Sources conflict.** SANA 1.6B and SANA1.5 1.6B cards now say **Apache-2.0** [V, pass 2]. An Oct 2025 commit tagged the 1.6B repo NVIDIA Open Model License [V, pass 1]. The **NVIDIA OML (24 Oct 2025) says "Models are commercially usable" and claims no rights in outputs** [V, summarised]. Either way commercial use is allowed. Text encoder under **Gemma Terms of Use + Prohibited Use Policy** [V]. Old 512px variant CC BY-NC-SA [V]. Same research-use boilerplate. | **Production candidate** (check per-repo tag and Gemma terms) | 9 GB (0.6B), 12 GB (1.6B) on A100 tests; <8 GB quantised claimed [V] | Fastest sub-2B family. Sprint = few-step distilled. |
| Lumina-Image 2.0 / **Neta Lumina** | 2025 | Lumina2 DiT, Gemma-2B text, Flux 16-ch VAE [V] | ~2.6B (Lumina 2) [U] | Official card: **Apache-2.0**, no extra terms [V, pass 2]. Mirrors say FAIPL (outdated?) [U]. Upstream Lumina-Image-2.0 and Gemma terms not yet read | **Production candidate** | ~10–12 GB [E] | Anime fine-tune. A strong permissive anime alternative to SDXL. |
| **Z-Image / Z-Image-Turbo** | Nov 2025 | Single-stream DiT (arXiv:2511.22699) | **6B** [V] | **Apache-2.0** [V] | **Production** | ~16 GB bf16, ~8 GB fp8 claimed [V/U] | LoRA on Turbo degrades distillation. Train on Base [V]. |
| **FLUX.2 klein 4B** | 2026 | Rectified-flow transformer, Qwen3 text encoder [V] | **4B** [V] | **Apache-2.0** (4B and 4B Base) [V] | **Production** | ~13 GB (BFL). FP8 −40%, NVFP4 −55% [V] | Multi-reference editing (up to 4 refs) [V]. Base variant for LoRA. |
| FLUX.2 klein 9B / FLUX.2 dev | 2025–26 | rectified-flow transformer | 9B / 32B [K] | Non-commercial weights. Outputs may be used commercially per licence v2.1 text [V] | Research | 16–24 GB+ | Serving the model commercially needs a BFL licence. |
| FLUX.1 Kontext [dev] | 2025 | flow transformer, in-context editing | 12B [K] | FLUX.1 Non-Commercial [V] | Research | 12–24 GB with quantisation | Excellent editing, wrong licence. |
| **Qwen-Image / Qwen-Image-Edit-2511** | 2025 | MMDiT | **~20B** [V for base] | **Apache-2.0** [V] | **Production** (heavy) | Q4 GGUF ~11.5 GB file, 16–24 GB suggested. 8 GB at Q2 with quality loss [V/U] | Best permissive *editing* model found. Upper-quality reference and teacher. |
| Anima (CircleStone) | 2025–26 | – | – | Non-commercial [U] | Research | – | |

**Reading the table (updated after licence pass 2):** the production lane is **SDXL base + Animagine XL 4.0,
Neta Lumina, FLUX.2 klein 4B, Z-Image and Qwen-Image(-Edit/-Layered)**. **Revised:** the *small* models PixArt-Σ
(0.6B, OpenRAIL++-M) and SANA (0.6B/1.6B, Apache-2.0 or NVIDIA OML) are **production candidates too**. Their cards'
"research purposes only" wording is the same boilerplate the SDXL card carries, and the licence text governs.
This makes the sub-600M track ([03 §4](03-recommended-stack.md)) a possible production path, not only a learning exercise.

> **Lesson recorded:** model-card prose ("intended for research") ≠ licence. Always read the licence text. When card tag and LICENSE file conflict (ColorFlow), the stricter one governs until clarified.

**Dataset-provenance caveat [K].** Essentially every capable anime model was trained on scraped
web or booru images whose artists did not consent. Danbooru-derived datasets put the liability on
the user and require honouring opt-outs [V]. You cannot fully avoid inheriting this when using
pretrained models. You *can* (a) avoid adding unconsented data in your own fine-tunes, (b) test for
memorisation, and (c) disclose AI assistance honestly. This is an ethical position, not legal advice.

---

## Part C — Spatial and character conditioning

| Method | Source | Idea | Training cost | Licence notes | Relevance |
|---|---|---|---|---|---|
| **ControlNet** | Zhang et al., ICCV 2023 [K] | Trainable copy of the encoder fed a condition (pose, depth, lineart, edges), joined via zero-initialised convs | ~0.36B for SD1.5, more for SDXL [K]. Trainable on 24 GB with tricks | Code Apache. Each checkpoint varies. **xinsir ControlNet-Union-SDXL (pose, depth, lineart… in one model): Apache-2.0** [V, pass 2] | **Core.** Pose, depth and line-art control. |
| T2I-Adapter / ControlNet-LoRA | 2023 [K] | Lightweight condition encoders (~77M) [K] | Cheap | varies | Sub-100M conditioning, matches your size interest. |
| **IP-Adapter** | Ye et al. 2023 [K] | Decoupled cross-attention for image-prompt embeddings | ~22M adapter [K] | **h94/IP-Adapter: Apache-2.0** [V, pass 2] (image encoders: OpenCLIP, check). **FaceID variants depend on non-commercial InsightFace** [U, strongly indicated] | Style and reference conditioning. Avoid FaceID. |
| InstantID / PuLID | 2024 | Face-ID embeddings + landmarks control | – | Code Apache. **InsightFace antelopev2 weights non-commercial** [V via Replicate readme] | **Avoid.** Licence, and photo-face models are poor on stylised faces [E]. |
| **LoRA** | Hu et al. 2021 [K] | Low-rank update ΔW = BA on frozen weights | 2–50M params typical [K] | n/a | **Core** for character and style adapters. |
| DreamBooth / Textual inversion | 2022 [K] | Fine-tune or token-learn a subject | – | n/a | Background. LoRA-DreamBooth is the practical form. |
| Regional prompting / attention masks | community + papers [K] | Restrict each prompt or adapter to a mask region | none | n/a | **Core** for multi-character panels. |
| Multi-reference editing (FLUX.2 klein, Qwen-Image-Edit) | 2025–26 [V] | Native in-context reference images | none | Apache for these two | **Core alternative** to per-character LoRA. Test in the proof of concept. |

---

## Part D — Specialised computer vision (mostly the small-model territory)

| Task | Candidates | Size | Licence | Lane | Notes |
|---|---|---|---|---|---|
| Line extraction from colour art | **Anime2Sketch** [V MIT code; weights on Google Drive with no separate licence, treated as MIT, U] · **MangaLineExtraction** [V MIT] · lineart_anime annotator [U] | tens of M [K] | MIT | Production | Training-pair generator (see [04](04-data-strategy.md)). |
| Sketch simplification | Simo-Serra et al. 2016/2018 [K] | ~44M [K/U] | [U] | Research | Classic reference for rough→clean. Reimplementation project. |
| Depth | **Depth Anything V2 Small** [V Apache-2.0]. Base/Large/Giant are **CC-BY-NC-4.0** [V] | ~25M (S) [K] | as stated | Small = production | Use Small, or Blender depth (exact). |
| Pose | **DWPose** (code Apache-2.0, HF weights tagged Apache-2.0 with empty card) [V, pass 2] · RTMPose (MMPose code Apache-2.0, per-model weights unverified) [V] · **OpenPose: CMU non-commercial research-only licence** [V] | 10–100M | as stated | DWPose = production (weakly documented). **Never OpenPose models** | Stylised-anatomy accuracy must be tested. In ComfyUI choose the DWPose preprocessor. |
| Segmentation | **SAM 2: code + checkpoints Apache-2.0** [V, pass 2] | 39M–224M [K] | Apache | **Production** | Character and region masks. |
| Panel / balloon / text detection | Magi (research lane). Train YOLO-style on Manga109-s (commercial-allowed with attribution) [E] | 3–25M | – | own model → production | Good *first custom model* project. |
| Image embeddings / identity | **DINOv2: code + weights Apache-2.0** (except XRay-DINO / Cell-DINO, non-commercial) [V, pass 2], SigLIP / CLIP [K] | 21M (ViT-S) to 300M+ | Apache | **Production** | Fine-tune contrastively on your characters → identity verifier. |
| Super-resolution | Real-ESRGAN anime variant (BSD-3) [K] | ~17M [K] | BSD | Production | Final 2× upscale. |
| Layer decomposition | Qwen-Image-Layered [V Apache] | ~20B [U] | Apache | Production (cloud/24 GB) | |

---

## Part E — Language models for the writing system

| Model | Licence | Size | Lane / use |
|---|---|---|---|
| Hosted Claude / GPT (you have access) | Commercial API ToS | – | Creative drafting, critique, planning, storyboard proposals |
| **Qwen3** dense 0.6B–32B, MoE 30B-A3B [V] | **Apache-2.0** [V] | 4B/8B fit 6–8 GB at Q4 [E] | Local extraction, tagging, continuity lint, JSON |
| **Gemma 4** (Apr 2026) [V] | **Apache-2.0** [V] | various [U] | Alternative local model |
| Gemma 3 [V] | custom Gemma terms, derivatives inherit [V] | 1B–27B | Avoid for fine-tunes you might distribute |

The small LLM's limits [E, to test]: reliable at *extraction*
("list every character in this scene and their outfit") and *classification*. Unreliable at
*long-range plot reasoning* and *voice*. Hence the hybrid set-up (D-004).

---

## Part F — Ranking matrix (pre-benchmark, image base candidates)

Scores 1–5, **[E] our judgement before any measurement**. The proof of concept replaces them with data.

| Criterion (weight) | SDXL-anime (permissive ckpt) | FLUX.2 klein 4B | Z-Image | Qwen-Image-Edit-2511 | SANA 1.6B / PixArt-Σ |
|---|---|---|---|---|---|
| Artistic quality (×3) | 4 | 4 | 4 | 5 | 3 |
| Character consistency (×3) | 3 (LoRA + IP-Adapter) | 4 (multi-ref) | 3 | 5 (edit-based) | 2 |
| Controllability (×2) | **5** (ControlNets) | 3 | 3 | 4 | 3 |
| Local hardware fit (×2) | **5** | 3 | 3 | 1 | 4 |
| Fine-tuning feasibility (×2) | **5** | 4 (Base variant) | 3 | 2 | 4 |
| Training and inference cost (×1) | 5 | 3 | 3 | 1 | 5 |
| Licence (×3) | 4 (Animagine: OpenRAIL++-M) | **5** | **5** | **5** | 4 (OpenRAIL++ / Apache + Gemma terms) |
| Ecosystem (×1) | **5** | 3 | 3 | 4 | 2 |
| Integration complexity (×1) | 5 | 4 | 4 | 3 | 3 |
| Maintainability (×1) | 3 (aging arch) | 4 | 4 | 4 | 3 |
| **Weighted total (/95)** | **81** | **73** | **68** | **71** | **62** |

Interpretation: **SDXL-anime + ControlNet is the safest local baseline. FLUX.2 klein 4B is the
strongest permissive challenger. Qwen-Image-Edit is the quality ceiling and teacher.** The decision
should come from the proof-of-concept benchmark, not this table.
