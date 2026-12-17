# 07 — Story Writing and Storyboard Architecture

## 1. Writing system: what it must do, and the honest limits

- **Hosted frontier LLMs** are good at ideation, alternatives, critique, dialogue polish and plot-hole spotting *when given the relevant facts*. They are bad at remembering 300 chapters on their own. Context windows are large but attention is uneven, and cost grows with context [K].
- **Small local LLMs (4–8B)** are good at extraction and classification into a fixed schema ("which characters appear, what changed"). They are poor at subtle long-range reasoning and voice [E, to test in experiment W1].
- **So the memory is not in the model.** It lives in structured files the models read and update under your review.

## 2. Story memory design

```
story/
  world/            # world bible: one Markdown file per topic, with YAML front-matter
    cosmology.md  pantheons/  realms/  magic/darkness.md  politics/  history/timeline.yaml
  characters/       # shared with the visual registry (doc 06): personality, arcs, relationships
  arcs/arc01.md     # premise, goals, turning points, planned reveals
  chapters/ch001/
     outline.md  script.md  summary.md        # summary auto-drafted, human-approved
     facts.yaml                               # state changes introduced in this chapter
  threads.yaml      # open mysteries, foreshadowing (planted_in, payoff_planned, status)
  canon_rules.yaml  # hard constraints ("Erebus-figure cannot enter the mortal realm unaided")
```

Retrieval: a small embedding index (e.g. FAISS, or SQLite + sqlite-vec) over paragraphs, plus **exact
structured lookups** (character state at chapter N = fold of `facts.yaml` up to N).

**Hierarchical summaries:** scene → chapter → arc. Each level is ~10× shorter. A writing call gets
canon rules + the arc summary + the last 3 chapter summaries + retrieved facts for the characters and places involved.

**Knowledge graph?** Not initially. `facts.yaml` events + a fold function *is* a temporal graph. Move to a graph DB only if queries become painful (decision D-007).

### Continuity check pipeline (per new chapter draft)
1. Local LLM extracts claims → `{entity, attribute, value, chapter}`.
2. Code compares the claims against state at chapter N−1 and against canon rules. It flags contradictions, and introductions of characters who are elsewhere.
3. Hosted LLM explains each flagged item and proposes fixes. **You decide.**
4. Approved facts are appended to `facts.yaml`.

### Writing assistant modes
Brainstorm (n alternatives with trade-offs) · Critique (structure, pacing, character motivation) · Plot-hole scan · Foreshadowing tracker · Dialogue punch-up in a character's voice (style card from the registry) · "Devil's advocate" reader. **No mode writes canon without your approval.**

## 3. From scene to panels: the structured storyboard

Pipeline: *outline → arc → chapter → scenes → beats → panels*. Panel instructions are JSON
(validated with a schema), proposed by a hosted LLM and edited by you:

```json
{
  "panel_id": "ch001_s03_p04",
  "beat": "Kael realises the shadow moved on its own",
  "emotional_weight": 4,
  "detail_budget": "high",
  "aspect": {"width": 800, "height": 1100},
  "gap_before_px": 300,
  "shot": "close-up", "angle": "low", "lens_mm": 35, "dutch_deg": 0,
  "camera_ref": "blender:village_lane/cam_low_04",
  "characters": [
    {"id": "kael", "version": "age8/village_tunic_v1", "pose_ref": "poses/recoil_02",
     "expression": "fear→wonder", "screen_pos": "right_third", "facing": "left",
     "eyeline_to": "shadow_tendril"}
  ],
  "background": {"location": "village_lane", "time": "dusk", "simplify": false},
  "lighting": {"key": "warm low sun from screen-left", "mood": "ominous", "rim": true},
  "fx": ["shadow tendril curling from feet"],
  "dialogue": [{"speaker": "kael", "text": "...it moved.", "type": "whisper", "placement_hint": "top_left"}],
  "continuity": {"180_axis": "kael-left/mother-right since p01", "props": ["basket in left hand"]},
  "transition_from_prev": "action-to-action"
}
```

**A dedicated trained Transformer for this?** Not now. Few-shot prompting of a hosted LLM with
your own approved examples will beat a small fine-tuned model until there are hundreds of approved
panels to train on [E]. After ≥300 approved panels, an SFT experiment (QLoRA on a 4–8B Apache model) is
a good learning project (experiment W3).

**Deterministic linters** run on every shot list:
- 180° rule (screen-side consistency per scene axis)
- shot-size variety (no 4 identical medium shots)
- balloon count and words per panel
- reading-order collisions
- "establishing shot exists for new location"

## 4. Blender staging vs direct AI sketches

| | Direct AI sketch | Procedural 3D staging | **Hybrid (recommended)** |
|---|---|---|---|
| Perspective correctness | weak | exact | exact |
| Location continuity | poor | exact (same set) | exact |
| Camera repeat / reverse shot | poor | exact | exact |
| Pose expressiveness | good but random | mannequin-stiff | AI adds acting over the 3D pose |
| Setup cost | none | high first time, then low | medium |
| Learning value for you | low | **high** (camera, perspective, staging) | high |
| Fight choreography | inconsistent | blockable frame by frame | good |

Hybrid flow: block characters and camera in Blender → export pose (OpenPose skeleton projected from
the rig), depth, normal, ID masks, a line render (Freestyle) of the set → condition generation → paint over.

**Assets:** a free rigged mannequin (Blender's Rigify metarig or MakeHuman-exported bodies) [K]. Build
locations from simple blocks first. Asset licences must be CC0 or CC-BY (Poly Haven, Kenney, BlenderKit-free; verify per asset).

## 5. Experiments
- **W1 [X]:** small local LLM vs hosted LLM on 50 extraction questions from 3 written chapters (precision/recall of facts).
- **W2 [X]:** shot-list quality. Hosted LLM few-shot vs zero-shot, judged by you blind against the scene's intent.
- **W3 [X], later:** SFT small model on approved shot lists vs few-shot hosted.
