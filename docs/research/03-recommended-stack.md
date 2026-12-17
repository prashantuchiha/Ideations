# 03 — Recommended Model Stack and the Small-Model Investigation

*All stack choices are **proposals to be confirmed by the proof-of-concept benchmark**. Hardware tiers are finalised when the laptop specs arrive.*

## 1. Design principles

1. **Constrain before you generate.** Every image step receives the strongest conditioning
   available: pose, depth, line, mask, palette and reference. Prompts describe only what is left.
2. **One model per job, swappable.** Every stage has a defined input/output contract ([09](09-system-design.md)), so a model can be replaced without touching neighbours.
3. **Production lane vs research lane.** Two lanes run side by side, and only production-lane models touch publishable art.
4. **Deterministic when correctness matters.** Colours, layout, lettering and assembly are handled by deterministic code, not models.
5. **Measure, then train.** No custom training until the proof of concept shows which stage dominates correction time.

## 2. Minimum viable stack (the proof of concept, existing models only)

| Stage | Tool / model | Lane | Why |
|---|---|---|---|
| Canvas, layers, manual work | **Krita** + **Krita AI Diffusion** plugin | – | Free, layer-native, and it is where you learn to draw. The plugin drives ComfyUI and supports SD1.5/SDXL/Illustrious, Flux 2 and Z-Image, plus Qwen models (manual download) from v1.40 [V]. Recommends ≥6 GB NVIDIA [V/U]. |
| Execution engine | **ComfyUI** (headless, bundled by the plugin, or standalone) | – | Node graphs serialise to JSON, which gives reproducibility and versioning. The largest model ecosystem. |
| Staging | **Blender** + free mannequin rig + simple location kit | – | Exact perspective, camera repeats, pose and depth maps, light direction. |
| Rough / panel generation | **Variant A:** SDXL-architecture anime checkpoint (licence-verified, e.g. Animagine XL 4.0 if confirmed) + ControlNet (openpose/depth/lineart) + IP-Adapter (non-FaceID) · **Variant B:** FLUX.2 klein 4B with multi-reference · **Variant C (cloud teacher):** Qwen-Image-Edit-2511 | A, B production. C production (heavy). | Compare the same scene across all three. |
| Line art | ControlNet-lineart re-render at low denoise **or** your inking · Anime2Sketch / MangaLineExtraction to extract | production | Baseline before any custom model. |
| Flats | **Deterministic**: gap-closing region fill + palette from character registry | – | Exact colours. |
| Shading | img2img at low strength with depth and normal from Blender + palette-locked toning | production | Baseline. |
| Lettering | Krita text tool + balloon templates (later: own placement script) | – | – |
| Assembly | Own Python script (Pillow) | – | – |
| Analysis tools | Depth Anything V2 **Small**, SAM 2, DWPose (all Apache-2.0) [V] | production | – |
| Writing | Hosted Claude/GPT + Markdown/YAML story bible in git | – | – |

**Where each piece runs (your GTX 1650 Ti 4 GB / 8 GB RAM, see [10 §7](10-hardware-and-cost.md)):**
- **Laptop:** Krita, Blender, studio-core, deterministic steps, the small CV models, SD1.5 rough thumbnails (fp32), local 4B LLM.
- **Rented GPU** (Krita plugin → remote ComfyUI): Variants A, B and C generation, line and shading passes on SDXL/klein, all LoRA training.

**Deliberately excluded from the MVP:** custom training, DiffSensei, StoryDiffusion, knowledge graphs, a web UI.

## 3. Advanced stack (months 3–9, only where evidence demands)

| Capability | Addition | Trigger to add it |
|---|---|---|
| Character identity | Per-character **LoRA** (and per costume version) on the chosen base, composed regionally (CharCom-style) | Proof of concept shows identity drift >X% of panels needing correction |
| Identity QA | Small **identity verifier**: DINOv2-S/SigLIP fine-tuned contrastively on your character crops | >1 character mix-up per 10 panels |
| Line cleanup | **Small U-Net / pix2pix** (10–60M) trained on your own rough→clean pairs | Line cleanup > 20% of correction time |
| Flat-region classifier | Small segmentation net assigning regions to palette slots | Manual flat assignment > 10 min/panel |
| Colourisation | **Cobra** (Apache-2.0, 200+ references, PixArt-α based) in production. MangaNinja (CC BY-NC) and ColorFlow (academic non-commercial) only as research baselines. Or own LoRA on a DiT (MangaDiT recipe) | Deterministic flats + toning insufficient |
| Editable layers | Qwen-Image-Layered (cloud or 24 GB) | Need to edit AI panels by layer |
| Storyboard predictor | Fine-tuned small LLM on your own approved shot lists | Only after ≥300 approved shot-list examples exist |
| Panel/balloon detector | YOLO-class model trained on Manga109-s + own data | Needed for dataset pipeline, and an ideal learning project |

## 4. The small-model investigation (your §7 question)

### 4.1 The hypothesis, stated precisely

> **H-small:** For a *conditional transformation* step whose inputs already fix composition, pose,
> identity and palette, a model of ≤600M parameters, adapted to our style, reaches output
> quality within an acceptable margin of a ≥4B model, *as judged by blind human preference and
> correction time*.

**Why it is plausible (intuition).** A text-to-image model has to *invent* everything: layout,
anatomy, identity, lighting and style. Its capacity is spent storing a huge distribution of possible
images. A model whose input already contains a sketch, a depth map and a palette only has to learn
a *local mapping*. That mapping is something like "make this line clean", "put cel shadows where the
depth gradient faces away from the light" or "render this region in this texture". The conditional
entropy H(output | inputs) is far smaller than H(output | text), so far less capacity is needed to
model it.

**Evidence for:**
- Image-to-image translation networks (pix2pix-class, tens of millions of parameters) handle edges→photo and sketch→clean-line well within narrow domains [K].
- PixArt-Σ (0.6B) reports SDXL-competitive text-to-image quality [P].
- SANA 0.6B exists as a working 1024px generator [V].
- MangaDiT reaches strong colourisation with only LoRA adaptation of a DiT [P].

**Evidence against / risks:**
- Small models fail on *rare* configurations: unusual angles, hands holding objects, dramatic foreshortening. These are exactly your hard benchmark cases.
- Quality of *texture and painterly light* scales with capacity [K].
- ~~Permissive small bases are scarce~~ **Revised (licence pass 2):** PixArt-Σ 0.6B (OpenRAIL++-M) and SANA 0.6B (Apache-2.0 / NVIDIA OML, Gemma-2 encoder terms) are production candidates. With its text embeddings pre-computed, PixArt-Σ 0.6B is a plausible candidate for **local inference on your 4 GB GPU** [E, test in S1]. That would be the first quality generator that runs on your own laptop.

### 4.2 The six approaches you asked to compare

| # | Approach | Where it fits | Expected outcome [E] | Experiment |
|---|---|---|---|---|
| 1 | Large pretrained + adapters | Rough generation, hard panels | Highest quality, 8–24 GB | Baseline in proof of concept |
| 2 | Efficient pretrained diffusion (SANA, PixArt-Σ, klein 4B) | Same tasks, faster | 80–95% of #1 quality, 1.5–5× faster | S1 |
| 3 | Specialised <600M models | Line cleanup, flats classifier, shadow masks, ID verify, detectors | Competitive on narrow tasks | S2, S3 |
| 4 | Distilled models | Few-step versions of #1/#2 (Sprint, Turbo, LCM-style), or task students trained on teacher outputs | 4–8 steps instead of 30. Some quality loss | S4 |
| 5 | Hybrid 3D + generative | Composition, perspective, locations | Biggest *consistency* win for the effort | Proof-of-concept variant |
| 6 | Sequential specialists | The whole pipeline | Easier to debug, more total latency | The architecture itself |

### 4.3 Experiments

- **S1 — Conditioning reduces required capacity [X].** Same 20 benchmark panels. Models: SD1.5 (0.86B), SANA 0.6B (research), SDXL-anime (2.6B), klein 4B. Conditions: (i) text only, (ii) + pose + depth, (iii) + rough line art + palette. **Measure** blind preference rank and correction minutes. **Prediction:** the quality gap between small and large models shrinks substantially from (i) to (iii). **Refuted if** the gap stays constant.
- **S2 — Tiny line-cleanup network [X].** 10–30M U-Net trained on about 2–5k synthetic rough→clean pairs (see [04 §6](04-data-strategy.md)), compared with Anime2Sketch and SDXL-ControlNet re-inking. Trainable on a 6–8 GB GPU [E].
- **S3 — Shadow-mask model [X].** Input line art + flats + Blender normal/depth + light direction. Output: binary shadow mask. Compare a 30–100M U-Net against img2img on a large model.
- **S4 — Task distillation [X].** Teacher = best permissive large model (e.g. Qwen-Image-Edit, Apache-2.0, so teacher outputs are usable). Generate 2–5k accepted transformations (e.g. flats→shaded in *your* style). Train a 100–400M student. Measure the quality ratio and speed-up.
- **S5 — Learning-only from-scratch DDPM [X].** 5–35M U-Net trained at 64×64 on your own character sketches. Not for production. Its purpose is to understand diffusion end to end.

**Decision rule:** a small model replaces a large one in the production lane when it reaches ≥90% of
the blind preference score **and** does not increase correction time. Otherwise it stays a learning artefact.

## 5. Why not the alternatives?

- **Why not one end-to-end comic model (DiffSensei-style)?** Unclear licences, B/W manga training data, heavy hardware, and you lose stage-level control and editable layers. Revisit if a permissive colour-webtoon model appears.
- **Why not hosted image APIs as the backbone?** They work against your "local inference" goal, carry recurring cost and changing ToS, and are hard to reproduce. They are acceptable as an occasional "second opinion" generator in the research lane.
- **Why not start with Illustrious/NoobAI despite quality?** Licence. Art made in year 1 should remain publishable in year 3. They can be benchmarked in the research lane as a quality reference.
