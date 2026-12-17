# 05 — Training and Post-Training Strategy

*Concrete configs are **provisional** until (a) the laptop specs arrive and (b) the proof of concept identifies which stage to train. Memory and time figures are [E] estimates with stated assumptions. Replace them with measurements.*

## 1. Which technique for which problem

| Technique | What changes | Data needed | Compute | Use it for | Don't use it for |
|---|---|---|---|---|---|
| Train from scratch | everything | huge (10⁶–10⁹ images for a general generator) | weeks of multi-GPU | tiny task nets (detector, line cleanup, verifier); learning-only DDPM | any general image generator (out of reach) |
| Full fine-tune | all weights | 10³–10⁵ | 24–80 GB GPU | small task models | multi-billion generators on your budget |
| Partial fine-tune | some blocks | 10³–10⁴ | moderate | adapting a detector head, last blocks of a ViT | – |
| **LoRA** | low-rank ΔW added to frozen weights | 15–300 images | 8–24 GB | characters, costumes, style, task behaviours (MangaDiT recipe) | changing what a model fundamentally *can* do |
| Adaptive LoRA (AdaLoRA, DoRA, LoKr) | rank budget or magnitude/direction split | same | same | when plain LoRA underfits or overfits | first attempts (start plain) |
| Adapters (IP-Adapter-style) | new cross-attention branch | 10⁴–10⁶ | high | general reference conditioning (use pretrained) | per-character identity (LoRA is cheaper) |
| **ControlNet-style** | trainable encoder copy + zero convs | 10⁴–10⁵ pairs | 24 GB+ | new *spatial* conditions (e.g. your shadow-mask or panel-layout condition) | things existing ControlNets already do |
| Supervised fine-tuning (LLM) | LLM weights or LoRA | 300–3,000 examples | 8–24 GB (QLoRA) | shot-list JSON in your format | creative quality (use hosted models) |
| Preference optimisation (DPO / Diffusion-DPO) | weights, from chosen/rejected pairs | 500–5k pairs | moderate | aligning to *your* taste once you have many A/B choices | early. Needs data you don't have yet. |
| Distillation | student mimics teacher | teacher-generated | moderate | fast few-step models, small task students (S4) | – |
| Pruning / quantisation / QAT | weights' size or precision | calibration set | low | fitting 4–8 GB GPUs | – |

**First training jobs, in the expected order (the proof of concept decides):** (1) character LoRAs →
(2) identity verifier → (3) small line-cleanup net → (4) shadow-mask net or colour-region classifier
→ (5) preference tuning, much later.

## 2. Diffusion and flow matching explained

### 2.1 Intuition first
Take a clean image and add a little noise, then more, until it is pure static. If a network can look
at any noisy image and say "this part is the noise", you can start from static and repeatedly
remove the predicted noise. The image *emerges*. Conditioning (text, pose, reference) tells the
network *which* image to emerge towards.

**Flow matching** (FLUX, SANA-1.5-era, Z-Image-class DiTs [K]) asks a simpler question. Draw a straight line
from a noise sample to a data sample, and have the network predict the *velocity* along that line. At
generation time, follow the predicted velocity from noise to image (an ODE). Straight paths need
fewer steps.

### 2.2 Formally

*DDPM (ε-prediction):* $x_t = \sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\varepsilon$, with loss
$\mathcal{L} = \mathbb{E}_{x_0,\varepsilon,t}\,\|\varepsilon - \varepsilon_\theta(x_t, t, c)\|^2$.

*Rectified flow / flow matching:* $x_t = (1-t)\,x_0 + t\,\varepsilon$, target velocity $v = \varepsilon - x_0$, with loss
$\mathcal{L} = \mathbb{E}\,\|v - v_\theta(x_t, t, c)\|^2$.

*Classifier-free guidance:* $\hat v = v_\theta(x_t,\varnothing) + w\,[v_\theta(x_t,c) - v_\theta(x_t,\varnothing)]$, which pushes the sample *towards* the condition by amplifying the difference.

*Latent diffusion:* all of this happens on a VAE latent ($8\times$ smaller per side for SD/SDXL/FLUX, $32\times$ for SANA's DC-AE [K]). That is why a 1024² image is only 128² (or 32²) positions for the denoiser.

### 2.3 Minimal flow-matching training step (PyTorch)

```python
import torch, torch.nn.functional as F

def flow_matching_step(model, vae, x_img, cond, opt):
    with torch.no_grad():
        x0 = vae.encode(x_img)                    # (B, C, H/8, W/8) latents; cache these in practice
    eps = torch.randn_like(x0)
    t = torch.sigmoid(torch.randn(x0.shape[0], device=x0.device))   # logit-normal timestep sampling
    t_ = t.view(-1, 1, 1, 1)
    xt = (1 - t_) * x0 + t_ * eps                 # point on the straight path
    v_target = eps - x0                           # constant velocity of that path
    v_pred = model(xt, t, cond)
    loss = F.mse_loss(v_pred, v_target)
    opt.zero_grad(set_to_none=True); loss.backward(); opt.step()
    return loss.item()

@torch.no_grad()
def sample(model, shape, cond, steps=28):
    x = torch.randn(shape)                        # start at noise (t = 1)
    ts = torch.linspace(1, 0, steps + 1)
    for i in range(steps):                        # Euler ODE integration towards data (t = 0)
        t, t_next = ts[i], ts[i + 1]
        v = model(x, t.expand(shape[0]), cond)
        x = x + (t_next - t) * v
    return x
```

## 3. LoRA, from intuition to code

**Intuition.** Fine-tuning changes a weight matrix $W$ ($d\times k$). The *change* needed to teach "this
character" is assumed to be simple, meaning it lives in a few directions. LoRA learns the change as a
product of two thin matrices, $\Delta W = BA$ with $B\in\mathbb{R}^{d\times r}$, $A\in\mathbb{R}^{r\times k}$, $r \ll d,k$.

**Numbers:** an attention projection with $d=k=1280$ has 1.64M weights. A rank-16 LoRA has
$16\times(1280+1280) = 40{,}960$, **2.5%**. $B$ starts at zero, so training starts *exactly* at the base model.

```python
class LoRALinear(torch.nn.Module):
    def __init__(self, base: torch.nn.Linear, r=16, alpha=16):
        super().__init__()
        self.base = base.requires_grad_(False)                 # frozen pretrained weight
        self.A = torch.nn.Parameter(torch.randn(r, base.in_features) * (1 / r))
        self.B = torch.nn.Parameter(torch.zeros(base.out_features, r))   # zero-init → no change at step 0
        self.scale = alpha / r
    def forward(self, x):
        return self.base(x) + (x @ self.A.T @ self.B.T) * self.scale
```

Multiple characters → multiple LoRAs. Applying two LoRAs *globally* mixes their identities (their
ΔW add up everywhere). Hence **regional application**: each LoRA (or reference) is active only inside its
character's mask (see [06](06-character-consistency.md)). That is the CharCom idea [V].

## 4. Candidate job specs (provisional)

### J1 — Character LoRA (per character, per costume version)
| Field | Value |
|---|---|
| Base | Proof-of-concept winner: SDXL-anime (U-Net) **or** FLUX.2 klein 4B **Base** (not distilled. Training distilled models degrades them, as reported for Z-Image-Turbo [V]) |
| Data | 20–40 images: turnaround (front, ¾, side, back), 8–12 expressions, 6–10 poses, 2–3 lighting setups. Generated → *curated by you* → corrected. Captioned with a fixed trigger token + variable attributes only (so outfit and pose stay promptable). |
| Inputs / outputs | latents of 1024² (SDXL: 4×128×128). Text embeddings cached. Output: LoRA safetensors (~20–100 MB) |
| Objective | base model's own (ε/v-prediction for SDXL, flow matching for klein) |
| Rank / alpha | 16 / 16 to start. Ablate 8, 32 |
| Optimiser / LR | AdamW 8-bit, 1e-4 (U-Net LoRA), cosine, 100-step warm-up |
| Batch | 1–2, grad-accumulation 2–4 |
| Steps | ~1,500–3,000 (≈ 80–100 epochs of 30 images). Checkpoint every 250 |
| Memory tricks | bf16/fp16, gradient checkpointing, cached latents and text embeddings, 8-bit Adam, fp8 base weights if needed |
| **VRAM [E]** | SDXL: ~8–12 GB (fits 12 GB, tight on 8 GB with fp8 base). klein 4B: ~14–20 GB bf16, ~10–12 GB with fp8 base → cloud 4090 |
| **Time [E]** | ~25–60 min on a rented RTX 4090 (≈ ₹15–60 per LoRA at ₹30–60/h) |
| Eval | identity-verifier similarity on 20 held-out prompts (new poses), palette ΔE, blind A/B vs reference-only, overfit check (SSIM to train images) |
| Ablations | rank, steps, caption style, with vs without regularisation images, LoRA vs multi-reference-only |
| Failure modes | outfit baked into identity; style leakage; pose copying; colour drift; face sameness across characters |

### J2 — Identity verifier (small, local)
- **Model:** DINOv2 ViT-S/14 (~21M) or SigLIP-B (~90M) backbone + 256-d projection head [K].
- **Objective:** supervised contrastive / triplet loss. Positives = same character (any costume). Hard negatives = other characters with similar hair or costume.
- **Data:** face and body crops from approved panels and the character sheets.
- **Train:** freeze backbone → train head (minutes on 4–6 GB). Then unfreeze the last 2 blocks.
- **Metric:** retrieval mAP / top-1 on held-out *chapters*. Calibrated threshold for "mismatch" flags.
- **Licence note:** do *not* use InsightFace models (non-commercial, photo-face domain).

### J3 — Line cleanup U-Net (sub-100M, learning-rich)
- **Input** 1×512×512 rough (greyscale), **output** 1×512×512 clean-line probability.
- **Arch:** U-Net, 4 down/up levels, channels 32-64-128-256-512 (≈ 8–30M params depending on blocks).
- **Loss:** weighted BCE (lines are sparse, so weight positives ×5–10) + Dice + optional perceptual loss on a line-feature network. Later add a PatchGAN discriminator (pix2pix) and compare.
- **Data:** synthetic pairs (doc 04 §6) for pre-training + your real rough/clean pairs for fine-tune and test.
- **Optim:** AdamW 2e-4, batch 8–16 at 512², mixed precision. **VRAM [E]** ~3–6 GB. Trains locally overnight.
- **Metrics:** F1 on line pixels at tolerance 2 px, Chamfer distance, human preference, *intent preservation* (does it keep your corrections?).

## 5. Experiment hygiene

- Every run records git commit, config YAML, dataset version hash, seed, model hashes, VRAM peak and wall-time, in MLflow (local file store) or plain JSON plus a notebook. **Start with JSON and adopt MLflow only once there are more than about 20 runs.**
- Fixed benchmark, never trained on.
- Change one variable per ablation.
- Log failures as carefully as successes. They drive the decision log.
