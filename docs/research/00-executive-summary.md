# 00 — Executive Summary and Feasibility Assessment

*Research pass 1, December 2026. Evidence labels are explained in [docs/README.md](../README.md).*

## 1. The one-paragraph answer

The project is feasible, provided it is treated as **a human-directed pipeline of mostly existing
models, deterministic tools and 3D staging**, with custom training reserved for the few places where
the proof of concept shows it is needed. It is not feasible as a single AI that turns script into
chapter. Professional-looking, *consistent* manhwa from a beginner artist on a laptop GPU is
achievable. The quality, though, will come from **constraints you supply**: character sheets, 3D
staging, pose and depth control, fixed palettes, per-region generation and human review. Raw model
size will not deliver it. That same fact makes your smaller-model question worth investigating
seriously: the more the problem is constrained, the less model capacity each step needs.

## 2. Feasibility by goal

| Your outcome | Feasibility in 6 months at 6–8 h/week | Comment |
|---|---|---|
| 1. Real AI/ML and artistic knowledge | **High** | The project gives you a natural curriculum. Most risk lies in spreading effort too thin. |
| 2. Reliable end-to-end workflow | **High** for a 10–30 panel workflow. **Medium** for a full chapter. | Existing tools (Krita + ComfyUI + Blender) cover about 80% of it on day one [E]. |
| 3. One high-quality pilot chapter (about 50–70 panels) | **Medium-low within 6 months. Medium-high by month 8–10.** | Total budget is about 180 hours [E]. A polished 60-panel chapter at, say, 1.5–3 accepted-panel-hours each is 90–180 hours of production alone [E]. We will measure the real number in the proof of concept. |
| 4. Reusable software and custom models | **Medium** | Reusable orchestration and a character registry are realistic. 1–3 small custom models are realistic. A custom foundation drawing model is not. |
| 5. Publishing | **Later. Depends on licences.** | See §4. Choose permissively licensed models *from day one* so finished art never needs redoing. |

## 3. Challenges to the brief

1. **The scope is about 5× the time budget.** At about 7 h/week you have roughly 180 h over six
   months [E]. The brief lists 18 production stages, 7 tracks, a 19-document research programme,
   two curricula and custom training. The roadmap ([13](13-roadmap.md)) therefore protects a narrow
   critical path: proof of concept → measure → fix the biggest bottleneck → repeat. Everything else is
   explicitly deferred.
2. **Your three reference series are each made by a studio team, not a solo artist.** Korean
   webtoon studios typically split work between a storyboard artist, line artists, colourists and
   background artists, and use 3D background assets heavily [K]. The AI/3D pipeline is effectively
   your substitute studio team. Set expectations accordingly: aim for their *storytelling clarity*
   first and their *rendering density* last.
3. **Training on professional manhwa is effectively closed to you, legally.** No dataset found
   licenses professionally published *full-colour Korean webtoons* for training with commercial use
   of derived weights. The best permissive academic option, **Manga109-s** (87 volumes), does allow
   commercial ML use with attribution and no redistribution [V]. It is black-and-white Japanese manga,
   though, useful for layout, panel and bubble models and not for your colour style. Your most valuable
   training data will be **your own approved outputs, your own drawings and a small set of
   commissioned layered files**. See [04](04-data-strategy.md).
4. **Many popular anime models carry licences that conflict with future monetisation.** This finding
   changes the plan the most:
   - NoobAI-XL prohibits commercialising model-generated products [V].
   - Illustrious-XL: the early release was share-alike and "discouraged" monetisation. The v1/v2 cards carry only a licence *tag*, with no licence text [V].
   - MangaNinja (CC BY-NC 4.0) and ColorFlow (Tencent academic non-commercial licence) are research-only. DiffSensei's code has no licence at all [V].
   - OpenPose models are under a CMU non-commercial licence. Use DWPose (Apache-2.0) instead [V].
   - FLUX.1 Kontext [dev] and FLUX.2 klein 9B weights are non-commercial [V].
   - InsightFace-based identity tools (InstantID, IP-Adapter-FaceID, PuLID) inherit non-commercial face-model weights [U, strongly indicated].

   **Permissive candidates do exist.** FLUX.2 klein 4B (Apache-2.0) [V], Z-Image (Apache-2.0, 6B) [V],
   the Qwen-Image family including Edit-2511 and Layered (Apache-2.0, ~20B) [V], SDXL base and
   **Animagine XL 4.0** (OpenRAIL++-M, "without any modifications") [V], **Neta Lumina** (Apache-2.0 on the official card) [V],
   **Cobra** (reference colouring, Apache-2.0) [V], plus SAM 2, DINOv2, DWPose, IP-Adapter and ControlNet-Union-SDXL (all Apache-2.0) [V].
   Full register: [docs/licences/licence-register.md](../licences/licence-register.md).
5. **"AI-generated art" has weaker copyright protection than human-made art.** The US Copyright Office
   (Part 2 report, 29 Jan 2025) requires human authorship. Prompts alone are generally insufficient.
   Human selection, arrangement and modification *can* be protected [V]. Your plan to take over
   sketching is therefore an artistic goal **and** a protection strategy. Indian law on this is
   unresolved in our research (open question Q-L3).
6. **Platform rules vary sharply.** Tapas' help centre states AI-generated content is not allowed [V,
   page undated]. Pixiv uses mandatory self-labelling [V]. No AI-specific rule was found in WEBTOON
   CANVAS' Community Policy as cached (updated 25 Nov 2025) [U]. Re-check before publishing.
7. **The 400–600M target.** This is a reasonable size for *transformation* steps, and probably too
   small for *open-ended composition* at your quality bar. Transformation steps include sketch → clean
   line, line → flats, flats → shading, reference-guided recolouring and identity checking. Open-ended
   composition means producing a new panel from text alone. Evidence for the transformation case:
   PixArt-Σ reports SDXL-competitive text-to-image quality at 0.6B [P]. SANA ships 0.6B and 1.6B
   models [V]. Line-extraction networks run at tens of millions of parameters [K]. Your conditioning
   hypothesis is testable, and the plan tests it directly (experiments S1–S4 in [03](03-recommended-stack.md)).
   **Update after licence pass 2:** the best-researched small models are usable in the production lane after all.
   **PixArt-Σ (0.6B)** is under CreativeML OpenRAIL++-M, the same licence as SDXL. **SANA (0.6B/1.6B)** is Apache-2.0 on its current cards,
   and NVIDIA's Open Model License (on older tags) also allows commercial use. Their "intended for research purposes only"
   wording is model-card boilerplate (the SDXL card has it too), not a licence term [V]. The small-model track can
   therefore become a real production path if it wins the benchmark. It is not only a learning exercise.

## 4. Recommendations

**Architecture.** Do not build a standalone application first. Use **Krita** (where you draw, with
layers natively) + the **Krita AI Diffusion** plugin and **ComfyUI** (GPU execution, versionable
workflow graphs) + **Blender** (staging, pose and depth) + a thin **Python "studio-core" library and
CLI** of your own (character registry, story memory, provenance, chapter assembly) on **SQLite + files
in git**. Add FastAPI or React only when a workflow proves painful without them. See [09](09-system-design.md).

**Baseline models for the proof of concept, to be measured rather than assumed:**
- (A) an SDXL-architecture anime checkpoint with a permissive licence, for its mature ControlNet ecosystem and 6–8 GB friendliness
- (B) FLUX.2 klein 4B (Apache-2.0), for multi-reference editing
- (C) Z-Image (Apache-2.0)
- (D) as a cloud "upper-quality reference/teacher": Qwen-Image-Edit-2511 (Apache-2.0)

**Use deterministic tools where they beat AI:**
- panel layout and vertical assembly
- lettering and speech balloons
- flat-colour fills of closed line-art regions
- palette enforcement
- 3D camera and perspective
- duplicate detection
- provenance tracking

**Writing.** Use hosted frontier LLMs (Claude, GPT) for creative and critical work. Use a small local
model (e.g. Qwen3 4B/8B, Apache-2.0 [V]) for extraction, tagging and continuity checks. Story memory
lives in structured Markdown/YAML in git, with a retrieval index. Use no knowledge-graph database until
plain structures fail.

**Training (first candidates, only after the proof of concept):**
1. Character LoRAs on the chosen base.
2. A small identity verifier (fine-tuned on crops of your own characters).
3. A small line-cleanup or colour-region model trained on pairs you generate.

No foundation-model training.

## 5. Hardware verdict (added after specs arrived)

Your laptop has a **GTX 1650 Ti (4 GB)** and **7.8 GB RAM, 86% used at idle**. It is a good *studio* machine for:
- Krita, Blender staging, writing and orchestration
- small models: SD1.5 roughs, depth, pose, line extraction, a 4B local LLM
- training the small learning models (line cleanup, identity verifier, tiny DDPM)

It is **not** a production inference machine. SDXL is impractical and the 4B+ models are out of reach. GTX 16-series cards also need fp32 to avoid black/NaN images in Stable Diffusion [V, blog reports].

**Plan change (D-009): "local studio, rented engine".** Krita on the laptop connects to ComfyUI running on a
rented RTX 4090 during weekend sessions. The proof of concept costs about ₹310–730 in GPU time [E]. The cheapest high-impact upgrade is
**16 GB RAM** (if upgradable). A desktop GPU comes only if the proof of concept shows cloud cost or latency is the real bottleneck.
The 4 GB constraint also makes the **small-model track more valuable**: anything that wins there runs on your own machine.
Details: [10 §5–7](10-hardware-and-cost.md).

## 6. What happens next

1. **You:** confirm the exact Nitro 5 model (sticker) and RAM "slots used". Then decide on the RAM upgrade (16 GB minimum, 32 GB preferred; the likely AN515-55 has 2 slots, max 32 GB). Tell me whether you have a drawing tablet.
2. **Weeks 1–4:** set up the environment, learn Krita basics, write the proof-of-concept scene, and design two characters (with AI help, and your own sketches in parallel).
3. **Weeks 5–9:** run the [proof of concept](14-poc-plan.md) with 2–3 workflow variants and record time, VRAM and the corrections each needed.
4. **Week 10:** decision review. Pick the base model, and fine-tune only the stage that cost the most correction time.

## 7. The decisions that matter most (see [decision log](../decision-log.md))

| ID | Decision | Status |
|---|---|---|
| D-001 | Krita + ComfyUI + Blender + thin Python core, not a standalone app | Proposed |
| D-002 | Use only permissively licensed models in the "production lane". Keep a separate "research lane" for non-commercial models. | Proposed |
| D-003 | No training before the proof-of-concept baseline | Proposed (your request) |
| D-004 | Hybrid LLM setup: hosted for creative work, local for narrow tasks | Proposed |
| D-005 | Treat the sub-600M generator as a research track. Production uses whatever passes the benchmark. | Proposed |
| D-006 | Deterministic-first for flats, lettering, layout and assembly | Proposed |
| D-009 | Local studio (laptop) + rented GPU engine (remote ComfyUI) until a hardware upgrade | Proposed |
| D-010 | Licence rules: the licence text governs over card prose; the stricter of tag/file wins; no licence = no permission | Proposed |
