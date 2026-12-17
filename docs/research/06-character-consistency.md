# 06 — Character Consistency Strategy

Character consistency is the top priority. No single technique solves it. **It is solved by
layering cheap, reliable constraints and then verifying.**

## 1. The layered approach (from most reliable to least)

| Layer | Mechanism | Fixes | Cost |
|---|---|---|---|
| 0. Design for consistency | Distinctive silhouettes, hair shapes and costume motifs. Limited palette (4–7 key colours per character). Avoid near-identical designs between main characters. | Everything downstream | Design time |
| 1. Canonical references | Turnaround sheet (front, ¾, side, back), expression sheet (12+), hand sheet, costume sheets per *version*, colour chips (hex, OKLab) | Shared truth for humans and models | One-off per character/version |
| 2. 3D proxies | Blender mannequin scaled to the character's proportions (height, head ratio); simple hair and costume proxies | Proportions and height relations across panels | 2–4 h per character [E] |
| 3. Spatial control | Pose, depth and lineart ControlNets from 3D or your sketch | Pose and proportion drift | none at runtime |
| 4. Identity conditioning | (a) per-character **LoRA** per costume version, **or** (b) multi-reference editing (FLUX.2 klein / Qwen-Image-Edit) with sheet crops, **or** (c) IP-Adapter (non-FaceID) | Face and hair identity | LoRA training (~₹15–60 each, cloud) [E] |
| 5. Regional isolation | Each character generated or inpainted **only inside its own mask** with its own LoRA/refs | Multi-character mixing | Workflow complexity |
| 6. Colour lock | Deterministic flats from registry palette. Shading only modulates value. | Colour drift | none |
| 7. Verification | Identity verifier + palette ΔE + VLM checklist ("scar on left cheek? earring?") | Catch what slipped | seconds per panel |
| 8. Retrieval | Pull the last N accepted panels of this character (same costume version) as references | Long-range drift | none |

## 2. Multi-character panels without mixing

Recommended procedure (to be validated in the proof of concept):

```
1. Stage in Blender: both mannequins, camera, light → render pose, depth, per-character ID mask
2. Generate the composition once with *neutral* identity (pose + depth control, no character LoRAs)
3. For each character c:
      inpaint mask_c (dilated ~8–16 px) with LoRA_c / refs_c + pose_c, denoise 0.5–0.8
4. Harmonise the seams with a low-denoise pass over the whole panel (no LoRAs)
5. Verify each mask region against registry: identity sim(c) > τ_c and sim(other) < τ_other
```

Why not just prompt both characters with two LoRAs at once? LoRA deltas add globally and attention
"bleeds" attributes between subjects. This is a well-known failure [K] and is what CharCom and
DiffSensei address with composed or masked adapters [V].

## 3. Persistent character registry (schema sketch)

Files are the source of truth (human-editable, git-diffable). SQLite indexes them.

```yaml
# registry/characters/kael/character.yaml   (example, protagonist name is a placeholder)
id: kael
display_name: "Kael"
role: protagonist
first_appearance: ch001
identity:
  species: human (half-primordial, hidden)
  age_by_arc: {arc1: 8, arc2: 15, arc3: 19}
  height_cm_by_age: {8: 128, 15: 168, 19: 181}
  head_to_body_ratio: {8: 5.5, 15: 7.0, 19: 7.5}
  distinguishing_marks:
    - {what: "faint dark vein pattern on left forearm", from: ch001, visible_when: "power active"}
  eyes: {colour: "#2B2F4A", pupil: "slit when awakened"}
  hair: {style: "messy, cowlick right", colour: "#1A1C24", highlight: "#4A5375"}
palette_slots: {skin: "#E9C9AE", skin_shadow: "#C99C86", hair: "#1A1C24", ...}
costumes:
  - id: village_tunic_v1
    valid: {from: ch001, to: ch006}
    sheet: refs/costumes/village_tunic_v1.png
    palette_overrides: {tunic: "#6B5B45"}
    lora: models/lora/kael_child_tunic_v1.safetensors   # tied to base model hash
appearance_states:      # injuries, transformations, ageing
  - {id: burn_scar_right_hand, from: ch014, to: null, ref: refs/marks/burn.png}
personality: {core: [...], speech_style: "short sentences, dry humour", fears: [...]}
abilities: [{id: shadow_step, unlocked: ch003, rules_ref: world/magic/darkness.md#shadow-step}]
relationships: [{with: mother_id, type: parent, notes: "..."}]
refs:
  turnaround: refs/turnaround_age8.png
  expressions: refs/expressions_age8/
embeddings: {verifier_model: idv-0.2, centroid: emb/kael_age8.npy, tau: 0.71}
```

The key rule: **every visual asset is version-scoped** (age stage × costume × appearance state). A
panel request resolves *"Kael in ch014"* → age 15, costume X, burn scar → the exact refs, LoRA and palette.

## 4. Proof-of-concept experiments

- **C1 [X]:** LoRA vs multi-reference (klein 4B) vs IP-Adapter on the same 10 panels. Measure verifier similarity, human 5-point identity score and correction minutes.
- **C2 [X]:** two-character panels. Joint prompt vs regional inpainting procedure. Count mix-ups.
- **C3 [X]:** long-range. Generate panels "50 chapters apart" (different lighting and outfit) and check if the verifier catches errors humans catch.
