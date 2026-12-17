# 12 — Six-Month Drawing Curriculum (manhwa-focused)

**Budget:** ~35% of 6–8 h ≈ **2.5 h/week**, ideally as **15–25 min on most days** plus one longer weekend session. Frequency beats session length for motor skills [K].

**Honest expectation:** 2.5 h/week for 6 months is ~65 hours. That takes a motivated beginner to a solid
"advanced beginner": confident gesture, basic construction, workable heads, faces and expressions, and simple perspective.
It does not reach professional anatomy. The plan therefore prioritises the skills that matter most for *directing* a
manhwa (storyboarding, staging, gesture, faces) over finish skills that the AI covers in the meantime.

## Tools
- **Krita** (free). Learn layers, transform, assistants (perspective rulers), brush stabiliser.
- **No tablet yet (your situation): start on paper. That is not a handicap.** Drawabox is designed for fineliner pen and paper, and gesture and construction drills are traditionally done on paper [K]. Kit: printer paper, a 0.5 mm fineliner, a pencil and a sketchbook, about ₹500 [E].
- **Getting paper into the studio:** photograph with your phone → the studio's `scan` step deskews, flattens lighting, thresholds and imports it as a Krita layer (a deterministic OpenCV pipeline, a nice weekend coding task). The tutor (Mode F) and Mode B work on scanned sketches too.
- **Buy a tablet around weeks 6–8,** before month 3 (faces, then digital inking and cel shading in Krita). Recommendation: an **entry-level screenless pen tablet** (e.g. Wacom One/Intuos S, XP-Pen Deco, Huion Inspiroy), typically a few thousand rupees [E, check current prices]. A pen display (screen tablet) is more intuitive but costs several times more. Not needed to start.
- **Blender** mannequin and a free pose-reference site (e.g. Line of Action for timed gesture practice) [K].

## Core references [K]
- *Drawabox* (free online course): lines, ellipses, boxes, form intensity. Do the lessons, not every challenge.
- Proko (YouTube and courses): gesture, figure, anatomy.
- Andrew Loomis, *Figure Drawing for All It's Worth* and *Drawing the Head and Hands* (classic proportion systems).
- Michael Hampton, *Figure Drawing: Design and Invention*.
- Scott McCloud, *Understanding Comics* and *Making Comics* (visual storytelling, closure, panel transitions).
- Will Eisner, *Comics and Sequential Art*.
- Marcos Mateu-Mestre, *Framed Ink* (composition and cinematic framing).
- James Gurney, *Color and Light* (lighting logic, works for cel shading too).
- Sycra, Marc Brunet, Sinix Design and similar channels (digital painting, cel shading, design fundamentals).

## Monthly plan

| Month | Focus | Weekly drills (examples) | Studio integration (Mode F) | Milestone piece |
|---|---|---|---|---|
| 1 | **Line control, basic forms (on paper); Krita basics with mouse** | Ghosted lines and ellipses (Drawabox L1–2), 50 boxes, 10 min gesture daily (30–60 s poses) | Line-confidence check (stroke wobble), box perspective check | A page of 3D primitives combined into simple props |
| 2 | **Gesture + figure construction** | Gesture (Line of Action), mannequinisation (bean/robo), proportion at 3 ages (8/15/adult) | Pose-estimator proportion overlay vs your character's proxy | Your two proof-of-concept characters as construction mannequins, 6 poses each |
| 3 | **Heads, faces, expressions** | Loomis head at 8 angles, 12-expression sheet, eyes and mouths | Face-angle and landmark consistency; expression-intent critique | Expression sheets for both characters |
| 4 | **Perspective + backgrounds + camera** | 1/2/3-point boxes in rooms, the proof-of-concept location from 4 camera angles (use Blender as an answer key) | Vanishing-point checker, Blender overlay comparison | Location establishing shot + 3 reverse angles |
| 5 | **Hands, clothing folds, light and cel shading** | Hand sheets (construction), fold types (7 classic fold types), 2-tone shading on spheres → characters | Light-direction consistency, value grouping | One fully shaded character panel by you (AI only for flats) |
| 6 | **Visual storytelling + action + storyboarding** | Thumbnails: 3 versions of the same scene, action lines of motion, impact frames | Storyboard linter (180° rule, shot variety) + VLM critique | **You storyboard the pilot chapter's key scene yourself** |

Throughout: one **"master study"** per fortnight. Analyse (not copy for publication) a page of a series
you admire: shot sizes, gutter timing, where the eye travels. Write 5 bullets. This builds the visual
vocabulary the art-direction exploration needs.

## The draw → feedback → compare → redraw loop
See [08 §3](08-drawing-workflow-and-tutor.md). Weekly rule: **at least one piece passes through the full loop**, and
attempt_1 and attempt_2 are saved side by side in `practice/YYYY-WW/`.

## Art-direction exploration (in parallel, months 2–4)
Use the AI pipeline to render **the same three test panels** in 4–5 candidate directions. Vary
line weight (thin uniform vs tapered heavy), shading (1-tone cel vs 2-tone + painterly light), palette
temperature, background density and face realism. Treat your three reference series as
*axes to analyse* (cinematic clarity, emotional range, silhouette and atmosphere), not styles to copy.
Pick one direction, then write a 1-page **style guide**:
- line weights in px at 1600 width
- shadow colour rules
- face proportions
- detail-budget rules per panel type

The style guide becomes the training target for any style LoRA.
