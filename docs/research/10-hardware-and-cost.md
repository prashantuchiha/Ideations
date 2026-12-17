# 10 — Hardware and Cost Analysis

> **Pending input:** exact GPU model and VRAM, CPU, system RAM, free SSD space.
> Fill in [§5](#5-your-machine-to-be-completed). Everything below is a tiered plan with [E] estimates to be replaced by measurements in proof-of-concept week 1.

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

## 5. Your machine (to be completed)

| Item | Value | Implication |
|---|---|---|
| GPU / VRAM / TGP | _pending_ | selects tier in §2 |
| CPU | _pending_ | preprocessing speed, llama.cpp CPU fallback |
| RAM | _pending_ | offloading viability |
| Free SSD | _pending_ | model library size |
| OS | Windows (stated) | native ComfyUI/Krita. WSL2 for training scripts |

## 6. Upgrade guidance (if/when)
The architecture is GPU-agnostic (ComfyUI handles devices). The upgrade that changes the plan the most is
**a desktop or eGPU with 16–24 GB VRAM**, which moves klein 4B and Qwen-Image-Edit and most LoRA training local. Don't upgrade
before the proof of concept shows the GPU is the bottleneck and not human correction time.
