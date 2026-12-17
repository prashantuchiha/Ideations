# 10 — Hardware and Cost Analysis

> **Your machine (Dec 2026): GTX 1650 Ti 4 GB + 7.8 GB RAM.** See [§5](#5-your-machine) and [§7](#7-what-this-machine-means-for-the-plan).
> The result is **local studio + rented GPU engine** (D-009). §2–4 remain as the general tier reference.

## 1. Reality checks
- **Laptop GPUs are slower than their desktop namesakes**, because of power limits and thermals [K]. An "RTX 4070 Laptop" has 8 GB, and its sustained throughput depends heavily on the laptop's power limit (TGP) [K]. Long generation and training runs need good cooling. Monitor clocks.
- **System RAM matters as much as VRAM** for offloading and quantised models. 16 GB is tight. 32 GB is comfortable [E].
- **Disk:** model files are large. Budget ~60–150 GB for models [E] plus ~20–50 GB per year of project data.

## 2. What runs where (inference), by VRAM tier [E unless marked]

| VRAM | Comfortable | Possible with tricks (slower) | Not practical locally |
|---|---|---|---|
| **4 GB** | SD1.5 + ControlNet, all small CV models (depth S, pose, SAM 2 small, line extraction), local LLM 1–4B Q4 | SDXL with sequential CPU offload (minutes per image) | klein 4B, Z-Image, Qwen-Image |
| **6 GB** | SD1.5, SDXL fp16 with VAE tiling and partial offload | klein 4B NVFP4/FP8 (supported precision depends on GPU generation [U]) | Qwen-Image |
| **8 GB** | **SDXL + 1–2 ControlNets** at 1024², local LLM 7–8B Q4 | Z-Image fp8 (claimed ~8 GB [U]), klein 4B FP8, Qwen-Image-Edit Q2/Q3 GGUF (quality loss) | Qwen-Image at good quality |
| **12 GB** | SDXL + multiple ControlNets + IP-Adapter; klein 4B FP8; Z-Image fp8; SANA 1.6B [V: 12 GB at bf16 on A100] | klein 4B bf16 (BFL says ~13 GB [V]); Qwen-Image-Edit Q4 with offload | – |
| **16 GB** | the above + klein 4B bf16, Qwen-Image-Edit Q4 GGUF (~11.5 GB file [V/U]) | Qwen-Image-Layered quantised | – |
| **24 GB** | nearly everything here including Qwen family at Q8/FP8 and SDXL/klein LoRA training | – | – |

**Training feasibility [E]:**

| Job | 6 GB | 8 GB | 12 GB | 16 GB | 24 GB (cloud 4090) |
|---|---|---|---|---|---|
| Small task nets (J3 line cleanup, detectors, verifier head) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Identity verifier full fine-tune (ViT-S) | ✓ (small batch) | ✓ | ✓ | ✓ | ✓ |
| SD1.5 LoRA | ✓ | ✓ | ✓ | ✓ | ✓ |
| SDXL LoRA | ✗ | tight (fp8 base, cached latents) | ✓ | ✓ | ✓ fast |
| klein 4B / Z-Image LoRA | ✗ | ✗ | tight | ✓ (fp8 base) | ✓ |
| ControlNet training (SDXL) | ✗ | ✗ | ✗ | tight | ✓ |
| QLoRA 4–8B LLM | ✗ | 4B tight | 8B ✓ | ✓ | ✓ |

## 3. Latency targets (to measure)
Placeholders for proof-of-concept week 1. Measure, don't trust: s/image at 1024² for SDXL 30 steps, klein 4B (distilled, ~4 steps), Z-Image-Turbo (~8 steps), each with and without ControlNet. Record peak VRAM with `nvidia-smi --query-gpu=memory.used --format=csv -lms 200`.

## 4. Cloud costs

Assumption: **₹88 per USD** (check current rate). Prices are third-party snapshots, Apr–Oct 2026 [V/U]:

| GPU | $/h (community / marketplace) | ≈ ₹/h | Monthly budget ₹1,000 | ₹3,000 |
|---|---|---|---|---|
| RTX 4090 24 GB | $0.29–0.69 | ₹26–61 | 16–38 h | 49–115 h |
| A100 80 GB | $1.19–1.79 (RunPod community/secure) | ₹105–158 | 6–9 h | 19–28 h |

**What the budget buys [E]:**

| Job | GPU-hours | ≈ Cost |
|---|---|---|
| One character LoRA (SDXL or klein 4B) incl. a couple of retries | 1–2 h on 4090 | ₹30–120 |
| 10 LoRA iterations (2 characters × costumes × ablations) | 10–20 h | ₹300–1,200 |
| Line-cleanup net J3 | local, or 2–4 h | ₹0–250 |
| Qwen-Image-Edit "teacher" generation of 2k images for S4 distillation | ~5–10 h | ₹150–600 |
| SDXL ControlNet training (custom condition, ~50k pairs) | 40–100 h on 4090 / 15–40 h A100 | ₹2,000–6,000 → **only with justification** |

**Free resources:** Google Colab and Kaggle free tiers are useful for small learning notebooks. They are not reliable for long training runs [K]. Hugging Face Spaces suit demos.

**Watch-outs:** interruptible or unverified hosts can effectively cost 20–40% more due to restarts [V/U]. Always checkpoint, and keep data on a network volume or pull from your blob store at start.

## 5. Your machine

*Provided 2026-12-17 (Task Manager screenshot).*

| Item | Value | Implication |
|---|---|---|
| dGPU | **NVIDIA GeForce GTX 1650 Ti, 4 GB GDDR6** (Turing TU117) + Intel UHD iGPU | **4 GB tier** in §2. No tensor cores on GTX 16-series [K], so fp16 gives memory savings but little speed-up. No native bf16 or fp8 [K]. |
| Known quirk | GTX 16-series cards often produce **NaN / black images in fp16** with Stable Diffusion. A Windows case study on this exact GPU reproduced it [V, blog]. The usual fix is fp32 for the U-Net and/or VAE (slower, more memory). | Run SD1.5 in fp32 (or fp32 VAE + upcast attention). Plan for that speed. |
| Measured by others | SD1.5 512² on a 4 GB GTX 1650, full precision: **~3.8 s/it** → ~25 steps ≈ 95 s per image [P, single user report] | Local rough thumbnails: OK. Production panels: no. |
| System RAM | **8 GB DDR4-2933 SO-DIMM, 1 of 2 slots used (single-channel)**. 86% used at idle, committed 12.0/15.1 GB, so Windows is already paging to disk | **The bigger bottleneck.** CPU offloading (needed for anything above SD1.5) needs free RAM you don't have. Krita + ComfyUI + browser will page to disk. |
| Laptop | **Acer Nitro 5 (bought 2020).** With GTX 1650 Ti + Intel UHD this is most likely the **AN515-55** (10th-gen Intel H-series). Exact model to be confirmed from the sticker underneath. | Upgrade options below assume AN515-55. |
| Storage | C: SSD (RAID) with **>100 GB free**; D: HDD (RAID) | Enough. Local models need only ~20–30 GB [E] (SD1.5, 2–3 ControlNets, small CV models, a 4B LLM, Krita, Blender), because the big models live on the rented pod. HDD for archives and exported chapters. |
| CPU | 2.5 GHz Intel (likely 10th-gen Core i5-10300H [U]) | Fine for preprocessing scripts and small CPU models |
| OS | Windows 11 | Native ComfyUI and Krita. WSL2 only if training scripts need it. |

## 7. What this machine means for the plan

**Honest verdict:** this laptop can be your **drawing, writing, orchestration and learning machine**,
and it can run **small models**. It cannot be the everyday inference machine for production-quality panels.
SDXL-class models are impractical (4 GB VRAM *plus* 8 GB RAM leaves nothing for offloading) [E]. FLUX.2 klein 4B,
Z-Image and Qwen-Image are out of reach locally.

### Revised deployment: "local studio, rented engine" (decision D-009)
```
Laptop (always)                                   Rented GPU pod (on demand, weekend sessions)
──────────────                                    ─────────────────────────────────────────────
Krita + AI Diffusion plugin ── HTTPS / SSH tunnel ──► ComfyUI (SDXL / klein 4B / Qwen-Image-Edit)
studio-core CLI, SQLite, git                        same versioned workflow JSON
Blender staging (Eevee/Workbench passes)            LoRA training scripts
small models: SD1.5 roughs, depth-S, pose, line
extraction, identity verifier, local 4B LLM
```
The Krita plugin can connect to a **custom remote ComfyUI server** (Connection → Custom Server) [V, via
RunDiffusion's guide]. On RunPod, expose port 8188 or use an SSH tunnel. Don't send plain HTTP over the internet [V/U].

### What runs locally on the GTX 1650 Ti 4 GB [E unless marked]
| Works | Notes |
|---|---|
| Krita, Blender staging (Workbench/Eevee passes for pose, depth, masks) | Blender Cycles renders will be slow. Workbench/Eevee are enough for guide passes. |
| SD1.5 (fp32) + 1 ControlNet at 512–768 px | ~1.5–3 min per image. Fine for **Mode A rough thumbnails** and learning. |
| Depth Anything V2 Small, RTMPose, line extraction, SAM 2 small | seconds each |
| Local LLM Qwen3 4B Q4 (~2.5–3 GB) | on GPU. Close Krita/ComfyUI while it runs. |
| **Training:** J3 line-cleanup U-Net (8–30M), J2 identity-verifier head, S5 tiny DDPM at 64², small detectors | fp32 or careful AMP (watch for NaNs). Overnight runs OK. |

### Cloud budget check for the proof of concept
- Proof-of-concept image generation: about 4 weekend sessions × 3 GPU-hours on an RTX 4090 ≈ **12 h ≈ ₹310–730**.
- Character LoRAs in month 3: ≈ ₹300–1,200.
- Fits the ₹1,000–3,000/month budget.
- **Hidden cost:** persistent storage for models between sessions (network volumes are billed monthly per GB [U]). Keep the volume small (≈50–80 GB), or re-download models each session.
- **Rule:** always stop the pod when you finish. Log ₹ per session.

### Upgrade priorities (when you choose to)
1. **RAM: 8 GB → 16 GB (or 32 GB).** For the AN515-55: **2 × DDR4 SO-DIMM slots, user-replaceable, max 32 GB, runs at up to 2933 MHz** [V: Kingston, Laptopmedia teardown, iFixit guide. Crucial lists 64 GB, an outlier]. **Confirmed 2026-12-17: 1 of 2 slots used, 8 GB at 2933 MT/s.**
   - **Minimum:** add one 8 GB DDR4 SO-DIMM (2933 or 3200; it runs at 2933) in the free slot → **16 GB dual-channel**. Dual-channel also roughly doubles memory bandwidth, which helps CPU-side work and the Intel iGPU [K].
   - **Better for this project:** 2 × 16 GB → **32 GB**. Krita, Blender and ComfyUI fit together, and SDXL becomes *possible* locally via CPU offload (slowly, minutes per image [E]) for occasional offline use.
   - Prices change (DRAM prices rose sharply in 2025–26 [U]). Check current local prices before buying. Buy modules listed as compatible for AN515-55 on Crucial or Kingston.
   - It's a 6-year-old machine. While the case is open, **clean the fans and consider re-applying thermal paste**. Long generation and training runs are sustained loads, and the GPU sits at 54 °C at idle.
2. **A desktop GPU box later** (laptop GPUs can't be upgraded, and eGPU needs Thunderbolt support you likely don't have [U]). A used or new **12–16 GB NVIDIA card** (e.g. RTX 3060 12 GB, RTX 4060 Ti 16 GB) moves SDXL, klein 4B and most LoRA training local [E]. Do this only after the proof of concept shows cloud cost or latency is the real bottleneck.
3. Until then, the cloud is cheaper than new hardware. ₹3,000/month for a year ≈ ₹36k, less than a 16 GB GPU box.

## 6. Upgrade guidance (general)
The architecture is GPU-agnostic (ComfyUI handles devices, local or remote). See §7 for your specific priorities.
