# 08 — AI-Assisted Drawing Workflow (Modes A–F) and the Drawing Tutor

## 1. Guiding rule

**The AI proposes on a separate layer, and you decide.** Nothing ever overwrites a human layer.
Every AI output lands in a new, named, provenance-tagged layer group in Krita (`AI/rough_v3 seed=… model=…`).

## 2. The modes

| Mode | You provide | Studio does | Output layers | Main tools | Human checkpoint |
|---|---|---|---|---|---|
| **A — AI rough** | panel JSON, character refs, Blender staging | conditioned generation of 2–4 rough options, desaturated and simplified | `AI/rough_opt1..4` | ControlNet pose/depth + LoRA/multi-ref; post-filter to sketchy greyscale | choose / combine / redraw |
| **B — Your rough → corrections** | your sketch layer | detects pose; compares proportions with the character's 3D proxy; overlays *correction guides* (not a replacement) and an optional corrected variant | `Guide/anatomy`, `Guide/perspective`, `AI/suggested_fix` | pose estimator, Blender proxy fit, vanishing-point solver, img2img at low denoise | you redraw |
| **C — Line art** | approved rough | clean line proposal preserving your intent; line weight from depth | `AI/lines` (+ vector option) | ControlNet-lineart re-ink → later J3 small model | diff overlay of changes vs rough |
| **D — Reference colouring** | approved lines | deterministic flats from palette, then AI fills only ambiguous regions | `Flats/*` per slot, `AI/flats_fix` | region fill + classifier, Cobra ref colouring (Apache-2.0); MangaNinja as a research baseline only (research lane) | spot check |
| **E — Finishing** | flats | shadow mask proposals from 3D light; highlights; FX; BG over-paint | `Shade/multiply`, `Light/screen`, `FX/*`, `BG/*` | depth/normal toon threshold, img2img at low strength | approve per layer |
| **F — Tutor** | any of your drawings + the goal | critique with explanations + exercises; *never* a silent replacement | `Tutor/markup` (arrows, construction lines), notes panel | VLM critique + geometric checks | you redraw, and the system compares attempts |

**The transition over time (built into the workflow, not a separate product):**
months 1–2 mostly A plus C–E, with you doing daily study outside → months 3–4 B on simple panels
(conversation shots) → months 5–6 B on most panels, and A only for hard angles and crowds → later C
for your own lines only when tired or time-boxed.

## 3. The Drawing Tutor (Mode F) in detail

### What can be checked *reliably*, and how

| Skill | Check | Reliability [E] |
|---|---|---|
| Proportions | Pose estimator keypoints → limb-length ratios vs the character's proxy and canonical ratios | Medium-high for clear poses. Fails on heavy foreshortening. |
| Perspective | Detect line segments (LSD/Hough) → estimate vanishing points → highlight lines that miss them | High for architecture |
| Pose naturalness | Joint-angle limits and centre-of-mass vs support polygon (balance) | Medium |
| Construction | Compare your sketch with a 3D mannequin posed by fitting the detected keypoints, overlaid as basic forms | Medium. Very instructive. |
| Line weight | Stroke-width histogram, silhouette vs interior width ratio | High (on vector/clean lines) |
| Values / lighting | Greyscale conversion → value-group count, light-direction consistency with normal estimate | Medium |
| Storytelling / composition | VLM critique against the panel's intended beat (rule of thirds, eyelines, focal point, tangents) | Low-medium. Useful as a *second opinion*, not a grade. |

### Honest limitation
VLM critiques of drawings are often generic or confidently wrong about anatomy [K]. The tutor therefore:
- grounds every comment in a *measurable* overlay where possible
- labels purely opinion-based comments as such
- asks you to rate each comment as "useful or not". That rating is your future preference data.

### The learning loop (per exercise)
```
1. You draw it (timed, no AI)              → saved as attempt_1
2. Tutor markup + 3 prioritised issues     → explanations + a targeted mini-drill
3. AI-assisted reference (optional)        → shown side-by-side, never over your layer
4. You redraw from scratch (no tracing)    → attempt_2
5. Tutor compares attempt_1 vs attempt_2   → progress log per skill
```

The progress log (per skill, over weeks) is the tutor's real value. It turns "I feel I'm not
improving" into data, and it selects the next week's drills from your weakest skills.

## 4. Guardrails against AI preventing skill growth
- Weekly **"no-AI" pieces** that are tracked separately.
- Tracing AI output is allowed only for *studies*, never for portfolio pieces, and logged as such.
- Mode A outputs are deliberately *rough and greyscale* so you still make the line and colour decisions.
- Every chapter records the human share per layer (from provenance). Watching it rise is a goal.
