# 13 — Six-Month Project Plan

**Assumptions:** 7 h/week average (6–8). Weekdays: 4 × ~45 min (learning, drawing drills, writing). Weekend: one ~3–4 h practical block.
Total ≈ **180 h**. Default split: AI/dev 40% (~72 h), drawing 35% (~63 h), writing 25% (~45 h). The split
**shifts by phase** (e.g. proof-of-concept weeks go AI-heavy). The plan is allowed to stretch: the gates are evidence-based, not date-based.

## Minimum viable result (target: end of week 9)
A **10-panel, coloured, lettered vertical-scroll sequence** with two consistent original characters
in one location, produced with existing models. It comes with a measured baseline:
- time per accepted panel
- corrections needed
- VRAM and latency
- identity and benchmark scores

## Tracks
T1 ML learning · T2 dataset engineering · T3 model experiments · T4 software · T5 drawing · T6 writing · T7 production.

## Month 1 — Foundations and set-up (weeks 1–4)
| Week | Objectives | Deliverables | Acceptance |
|---|---|---|---|
| 1 | Install Krita + AI Diffusion and Blender locally. Local check: SD1.5 fp32 at 512² (confirm no black images, record s/it and VRAM). Cloud check: RunPod 4090 pod with ComfyUI, Krita connected via Custom Server (SSH tunnel/HTTPS), SDXL at 1024², record ₹/session. Drawabox L1 starts. Write a 1-page story premise. | `experiments/E000-env-baseline.md` | Local SD1.5 and remote SDXL both work from Krita. Numbers and cost recorded. |
| 2 | ML units 1–3 (skim). Lines and ellipses daily on paper. Build the phone-photo `scan` → Krita-layer script (first studio-core code, test-first). **Done 2026-12-17:** `studio scan` (see `studio-core/README.md`), 18 tests. World bible skeleton (`story/world/`). Draft the proof-of-concept scene script (10 panels). | `story/` skeleton, `poc/script.md` | Script has dialogue, an action beat, and a hands/object moment |
| 3 | Character design for 2 proof-of-concept characters: your thumbnails + AI variations → choose. Palettes. Start the registry YAML. | 2 × `character.yaml`, turnaround v0 | You can describe each character's silhouette in one sentence |
| 4 | Blender: mannequin, one location blockout, 3 camera presets, export pose/depth passes. Studio-core repo skeleton with tests (assembly script first). | `blender/locations/poc_set.blend`, `studio assemble` works on dummy panels | Pose and depth images render headless from a script |

## Month 2 — Proof of concept and baseline (weeks 5–9)
| Week | Objectives | Deliverables | Acceptance |
|---|---|---|---|
| 5 | Storyboard the 10 panels (JSON + your thumbnails). Benchmark subset frozen (20 panels incl. hard cases). | `poc/board/*.json`, `benchmark/v0` | Linters pass. You approve the board. |
| 6 | Variant A (SDXL + ControlNet + IP-Adapter/refs) on all 10 panels | layers in `.kra`, job logs | Every output has provenance |
| 7 | Variant B (FLUX.2 klein 4B multi-ref, cloud if needed). Variant C teacher (Qwen-Image-Edit, cloud) on 5 hard panels. | same | Same scene instructions used for all |
| 8 | Line, flats (deterministic), shading, lettering, assembly → full vertical sequence | `exports/poc_v1.png` | Readable on a phone |
| 9 | Measure and write the **baseline report**: time per accepted panel, correction breakdown by stage, identity scores, VRAM/latency. Decision review. | `experiments/E001-poc-baseline.md`, decision log entries | Biggest bottleneck identified with numbers |

## Month 3 — Fix the biggest bottleneck (expected: character identity)
- Train J1 character LoRAs (cloud) and run C1/C2 experiments.
- Build the identity verifier J2 (ML unit 14).
- Registry v1: versioned costumes and appearance states.
- Drawing: heads, faces and expressions. Mode F v0 (proportion overlay).
- Writing: arc 1 outline, chapter 1 beat sheet.
- **Gate:** identity mix-ups ≤ 1 per 10 panels on the benchmark, or a documented reason why not.

## Month 4 — Line and colour pipeline + first small model
- J3 line-cleanup U-Net (ML unit 5) vs baselines (S2).
- Deterministic flats with region classifier v0. Palette ΔE QA.
- Art-direction exploration (4–5 directions, the same 3 panels) → style guide v1.
- Drawing: perspective and backgrounds, using Blender as the answer key.
- **Gate:** line and flat stages take ≤ 30% of correction time, or the next bottleneck is named.

## Month 5 — Second sequence (25–35 panels) + tutor
- Produce scene 2 of chapter 1 (action-heavy) with the improved pipeline. Measure again.
- S1 (conditioning vs capacity) experiment on the benchmark (research lane included).
- Mode F tutor loop running weekly. Progress log.
- Writing: chapter 1 script final, chapter 2–3 outlines, continuity pipeline v0.
- **Gate:** time per accepted panel down ≥ 30% vs the month-2 baseline.

## Month 6 — Pilot chapter draft
- Storyboard the full chapter 1 (~50–70 panels), with **you storyboarding the key scene** (drawing milestone).
- Produce it. A quality pass on the 10 most important panels.
- Evaluation: chapter-level review (doc 14 rubric) + 3 external readers.
- Retrospective: update all decisions, plan months 7–12 (likely chapter 1 polish, chapter 2, S4 distillation, Krita plugin).
- **Honest expectation:** the full chapter may be at "strong draft" rather than "publishable" quality at month 6. Publication is not a 6-month goal.

## Dependencies (critical path)
Hardware specs → environment baseline → proof-of-concept script and characters → Blender staging → proof-of-concept runs → baseline report → (LoRA | line model | colour) → sequence 2 → chapter 1.

## Risks and fallbacks (top 5; full register in doc 15)
| Risk | Fallback |
|---|---|
| Local GPU (4 GB) too small for anything beyond SD1.5 (**confirmed**) | All production generation on a rented GPU (D-009). Local = drawing, staging, small models. Consider a 16 GB RAM upgrade. |
| Weekly hours drop (work crunch) | Protect only the drawing dailies + 1 weekend block. Pause writing for that week. |
| Identity consistency won't converge | More 3D (hair and costume proxies), stricter regional inpainting, more manual paint-over |
| Over-engineering software | Rule: no new studio-core feature without a repeated manual pain in ≥2 sessions |
| Licence change on a chosen model | Lane system. Keep 2 production-lane candidates benchmarked. |
