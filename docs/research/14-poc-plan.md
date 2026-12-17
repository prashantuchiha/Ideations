# 14 — Proof-of-Concept Plan and Evaluation Framework

## 1. The scene (to be written by you; skeleton proposal)

*Two original characters, one location, ten panels.* Example skeleton (placeholder, change freely). It uses
your premise without committing canon:

> **Location:** a narrow, lantern-lit stone alley at dusk (reusable later).
> **Characters:** **A**, the 8-year-old protagonist. **B**, an older character who becomes his mentor or rival (role undecided).

| # | Beat | Shot / angle | Tests |
|---|---|---|---|
| 1 | Establishing: alley, dusk, A walking home | extreme long, high angle, tall panel | environment, scale, negative space |
| 2 | A notices his shadow lagging behind him | medium, eye level | body acting, lighting |
| 3 | Close-up: A's eyes, fear | extreme close-up | expression, identity |
| 4 | B appears at the alley mouth, silhouette | long, low angle, backlit | silhouette, multi-char staging |
| 5 | Conversation: B speaks | medium close-up (over A's shoulder) | 2 characters, 180° rule |
| 6 | Reverse: A answers, defiant | medium close-up (over B's shoulder) | camera reverse, identity under new angle |
| 7 | B tosses a small object (coin/charm); A catches it | medium, hands focus | **hands + object** |
| 8 | Action: the shadow lashes out on its own | dynamic, dutch angle, speed lines | action, FX |
| 9 | Impact / aftermath: B blocks it effortlessly | full body, wide | action readability, full-body both |
| 10 | Close-up: B's faint smile; A stunned (two-shot) | close two-shot | expressions, both identities in one frame |

## 2. Workflow variants (same instructions for all)
- **A:** SDXL-anime (licence-verified) + ControlNet (pose/depth from Blender) + IP-Adapter or reference images + regional inpainting.
- **B:** FLUX.2 klein 4B multi-reference editing + Blender depth/pose guides.
- **C (teacher, 5 hardest panels):** Qwen-Image-Edit-2511 on the cloud.
- **H (later, month 4+):** your own rough → Modes C–E.

Post-processing is identical for all variants (deterministic flats where applicable, lettering, assembly).

## 3. Measurements per panel (logged in the `job` and `review` tables)
| Metric | How | Notes |
|---|---|---|
| Time to accepted panel | stopwatch per stage (human minutes) + machine seconds | **primary metric** |
| Corrections | count and minutes by type: anatomy, hands, identity, costume, colour, perspective, composition, artefact | tells us what to train |
| Generations until acceptance | count | |
| Identity | human 1–5 vs character sheet + verifier similarity (after J2) | |
| Storyboard adherence | checklist from panel JSON (shot, angle, positions, eyelines, props) % satisfied | |
| Anatomy | human 1–5 + defect count (hands, limbs, joints) | |
| Composition | human 1–5 (focal point, readability) | |
| Colour consistency | ΔE2000 / OKLab distance per palette slot vs registry | |
| VRAM peak, latency | logged per job | |

## 4. Chapter-level evaluation framework (beyond single images)

| Dimension | Automated signal | Limitation | Human check |
|---|---|---|---|
| Character identity preservation | verifier cosine to version centroid. Cross-character confusion matrix. | Embeddings can latch onto clothing or colour instead of the face | 1–5 rating, flagged panels |
| Anatomy correctness | pose-estimator plausibility (joint limits) | estimators fail on stylised anatomy and occlusion | defect count |
| Pose / composition adherence | keypoint distance vs Blender pose; mask IoU vs staging masks | only valid when staging exists | checklist |
| Colour consistency | palette ΔE per slot | lighting legitimately shifts colours | spot check |
| Line-art preservation | Chamfer / F1 between approved line and final | colouring may cover lines intentionally | – |
| Environmental continuity | embedding similarity of BG crops for the same location. Prop checklist. | weak signal | checklist |
| Art-direction consistency | style embedding (e.g. Gram/CSD-style features) variance across chapter | coarse | side-by-side scroll review |
| Narrative continuity | facts.yaml lint | only catches recorded facts | reader review |
| Dialogue placement | reading-order solver + balloon-over-face overlap % | – | phone read-through |
| Sequential readability | none reliable | – | **cold read by 3 people**: "what happened?" |
| Originality | nearest-neighbour audit (doc 04 §8) | thresholds need calibration | review flagged |
| Human correction time | logged | – | – |
| Latency / VRAM | logged | – | – |

**Why not FID/CLIP-score as headline metrics?** FID needs thousands of images and measures distribution
match, not panel correctness. CLIP-score is weak on stylised art and composition [K]. They are logged as
secondary sanity signals only.

## 5. Fixed benchmark suite (built over weeks 5–9, extended to ~80 panels by month 4)
Composition: 20% conversation (simple BG) · 15% two-plus characters · 10% unusual angles (worm's/bird's-eye, foreshortening) · 15% strong emotion close-ups · 10% complex architecture · 15% dynamic action · 10% hands with objects · 5% costume changes / age variants. Plus a *long-range set*: same character "ch001 vs ch050" conditions.

Each benchmark item = panel JSON + staging files + any references. **Frozen and versioned. Never used for training.**

## 6. Decision review at week 9 (template)
1. Which variant has the lowest *time per accepted panel*?
2. Which correction category dominates? → that stage gets the next month.
3. Did any model's licence or VRAM make it unusable?
4. What surprised us? Update the decision log and risk register.
