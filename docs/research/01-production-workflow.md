# 01 — The Manhwa Production Workflow

*How the work is actually done, stage by stage, and where AI does and does not belong.*

## 1. The professional pipeline

Korean webtoon production is usually described with these stages and terms [K]:

```
Story planning (기획) → Script (글/시나리오) → Storyboard / thumbnails (콘티) → Sketch (스케치)
→ Line art (선화) → Flat colours (밑색) → Shading (명암) → Lighting / effects (효과)
→ Backgrounds (배경, often 3D-assisted) → Lettering (식자) → Vertical composition & export
```

Two facts shape everything else:

1. **Vertical scroll is a time medium, not a page medium.** In print manga, the page and the
   page-turn are the unit. In webtoons, the unit is the *scroll beat*. White or black space between
   panels controls time. Panel width is mostly fixed (the phone screen), and *height* plus *gap* control
   pacing [K]. Practical consequences:
   - Composition decisions are about *sequence* first, panel second.
   - Each panel needs one clear read, because a phone shows roughly one panel at a time.
   - Wide establishing shots are rarer and more valuable. Tall panels are used for falls, scale and impact.
2. **Studios separate *decisions* from *labour*.** The storyboard artist makes most of the creative
   decisions. Line, flat, shading and background staff execute against references. The same split
   suits you: **you own the decisions, and the AI, 3D and algorithms do the labour**. Over time you
   take back more of the labour too.

**Standard formats.** Commonly cited canvas widths are 690–800 px for upload and around 1600 px for
working files. Exact upload limits are per-platform and change [U]. Plan to **work at 2× the
platform width (about 1600 px) and downscale on export**.

## 2. Stage-by-stage analysis

Legend for "Best tool": **H** human decision · **D** deterministic algorithm or asset · **3D** Blender staging · **AI-L** large pretrained model · **AI-S** small specialised model.

### Stage 1 — Story concept and chapter script
- **Goal:** what happens and why it matters. Each chapter ends on a hook.
- **In → Out:** world bible, arc outline → chapter script with scene list and dialogue.
- **Skills:** structure, character voice, foreshadowing, pacing.
- **Creative decisions:** all major ones, and they are yours.
- **AI suitability:** high for brainstorming alternatives, critique, continuity checks and summaries. Low for authorship of key beats (your voice, your copyright).
- **Best tool:** H + AI-L (hosted LLM) + D (structured story memory in files).
- **Feeds:** storyboard. A scene list with emotional beats is the contract between writing and art.

### Stage 2 — Storyboard / 콘티 (the most important visual stage)
- **Goal:** decide *what the reader sees, in what order, for how long*. This covers panel count, shot size, angle, staging, eyelines, the 180° rule, balloon placement and gutter rhythm.
- **In → Out:** script scene → sequence of rough thumbnails with camera, pose and dialogue notes.
- **Skills:** visual storytelling, cinematography, staging, reading flow.
- **Creative decisions:** almost all of them.
- **AI suitability:** an LLM can propose a structured shot list (JSON) and critique pacing, and it is genuinely useful there. Image generation of thumbnails is useful as *throwaway options*. Final calls stay yours.
- **Best tool:** H + AI-L (shot-list proposals) + 3D (blocking characters and cameras in a reusable set) + D (layout templates).
- **Why 3D here:** it gives correct perspective, consistent locations and exact camera repeats across panels. Those are the three things diffusion models are worst at.

### Stage 3 — Character positioning and rough sketch
- **Goal:** gesture, proportions, staging and expression, readable but not clean.
- **In → Out:** storyboard panel + character sheet → rough sketch layer.
- **Creative decisions:** pose, acting, expression.
- **AI suitability:** high in *Mode A* (AI-generated rough from pose, depth and references) and *Mode B* (suggestions on your rough).
- **Best tool:** 3D (pose and depth from Blender mannequins) → AI-L conditioned generation, or your own sketch.
- **Failure modes to expect:** hands, foreshortening, character blending in multi-character panels, drifting outfits.

### Stage 4 — Clean line art / 선화
- **Goal:** controlled, deliberate lines, with weight variation for depth and focus.
- **In → Out:** approved rough → clean line layer (ideally separate layers for characters and background).
- **AI suitability:** high. This is a constrained *transformation* task and a strong candidate for a small model (AI-S).
- **Deterministic help:** vectorisation, stroke smoothing, line-weight by depth (from the 3D depth map).
- **Risk:** AI "cleaning" silently changes anatomy or intent. The pipeline must *diff* rough against clean.

### Stage 5 — Flat colours / 밑색
- **Goal:** every region filled with the correct base colour from the palette. This is pure labour.
- **AI suitability:** medium. **Deterministic first.** Closed-region flood fill (with gap-closing, e.g. "trapped-ball" filling [K]) plus per-region palette assignment covers most of it. AI-S can classify regions into palette slots (hair, skin, coat…) using the character sheet. Reference-colouring models (MangaNinja, ColorFlow, Cobra, MangaDiT) are the AI-L option.
- **Why deterministic matters:** colour consistency is a *hard constraint* (hex values from the registry). Diffusion models produce colour drift by nature.

### Stage 6 — Shading / 명암 (cel shadows, occasional painterly light)
- **Goal:** form and mood. Usually 1–2 shadow tones plus highlights, applied as Multiply and Screen layers.
- **AI suitability:** high and well-constrained. The light direction and depth come from 3D. An AI-S or AI-L model proposes shadow *masks*, and a deterministic step applies palette-correct shadow colours.
- **Deterministic help:** normal and depth maps from Blender give a physically plausible shadow-mask baseline. Toon shading thresholds it [K].

### Stage 7 — Lighting, effects and backgrounds
- **Goal:** atmosphere, focus, speed lines, magic FX, environments.
- **Best tool:** 3D (reusable locations rendered to line and colour passes) + AI-L (painterly over-paint, img2img at low strength) + D (screentone or speed-line generators, gradient maps).
- **Your art direction** (detail by panel importance) maps onto a per-panel "detail budget" field in the storyboard JSON.

### Stage 8 — Lettering / 식자
- **Goal:** balloons, captions and SFX that read in the right order without covering acting.
- **AI suitability:** low for rendering, medium for *placement suggestions*. A heuristic optimiser using face and body masks plus reading order works well [E].
- **Best tool:** D (balloon templates, fonts, layout optimiser) + H.

### Stage 9 — Vertical composition and export
- **Goal:** stitch panels with gutters into the scroll and slice for each platform.
- **Best tool:** **D only**. A Python script with Pillow and a layout spec. No AI.

### Stage 10 — Continuity and quality review
- **Goal:** catch identity drift, outfit errors, 180° rule breaks, palette errors and misplaced props.
- **Best tool:** AI-S (identity embeddings, palette ΔE checks) + AI-L (VLM critique against the storyboard) + H (final sign-off).

## 3. Summary matrix

| Stage | Creative weight | Deterministic | 3D | AI-L | AI-S | Human checkpoint |
|---|---|---|---|---|---|---|
| Script | ★★★★★ | memory, structure | – | ✓ ideation, critique | ✓ extraction | ✓ |
| Storyboard | ★★★★★ | templates | ✓ blocking | ✓ shot list | – | ✓ (key) |
| Rough | ★★★★ | – | ✓ pose and depth | ✓ | – | ✓ |
| Line art | ★★★ | smoothing, weight | depth→weight | ✓ | ✓ **candidate** | ✓ |
| Flats | ★ | ✓ **primary** | id-pass masks | fallback | ✓ region classifier | spot check |
| Shading | ★★ | apply tones | ✓ light and normals | ✓ | ✓ **candidate** | ✓ |
| BG / FX | ★★★ | tones, speed lines | ✓ **primary** | ✓ over-paint | – | ✓ |
| Lettering | ★★★ | ✓ **primary** | – | placement hints | – | ✓ |
| Assembly | ★★ | ✓ **only** | – | – | – | ✓ |
| QA | – | ΔE, layout lint | – | ✓ VLM critique | ✓ identity | ✓ |

**Key insight for model selection:** only *rough generation* (and to a lesser degree BG/FX over-paint)
needs a large, open-ended generative model. Every other AI step is a **conditional transformation**
with strong inputs. That is where your sub-600M models have a real chance (see [03](03-recommended-stack.md) §4).

## 4. Where synthetic AI workflows diverge from real artists (watch-outs)

- Artists **construct**: gesture → forms → anatomy → contour. Diffusion **denoises**: global
  composition → texture. AI roughs often have "rendered" detail with broken construction underneath.
  The tutor mode must critique construction, not surface.
- Artists vary line weight *meaningfully* (silhouette > interior, near > far, light side thinner).
  Line extraction from finished colour panels produces *uniform* or *colour-edge* lines. See
  [04 §6](04-data-strategy.md) for why that matters for training pairs.
- Artists choose what to omit, and simplification is a skill. Models add detail by default. A
  per-panel "detail budget" plus low-detail prompting or LoRA is needed.
