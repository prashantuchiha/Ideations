# Decision Log

Format: ID · date · status (Proposed / Accepted / Superseded / Rejected) · decision · alternatives · evidence · how to falsify.
Your acceptance turns *Proposed* into *Accepted*. Revisit when new evidence arrives.

---

### D-001 · 2026-12-17 · Proposed
**Decision:** Build on Krita (+ AI Diffusion plugin) + ComfyUI + Blender, glued by a thin Python `studio-core` with a CLI. No standalone app yet.
**Alternatives:** standalone FastAPI + React app; ComfyUI-only; Krita-only.
**Evidence:** Krita AI Diffusion already supports SDXL/Illustrious, Flux 2, Z-Image and Qwen models via ComfyUI [V]. Layers are native, and you need Krita to learn drawing anyway.
**Falsify:** if after the proof of concept >30% of your time goes to moving files between tools, build a Krita plugin or a small UI.

### D-002 · 2026-12-17 · Proposed
**Decision:** Two lanes. *Production* = weights and outputs usable commercially (Apache-2.0 / OpenRAIL++-class, verified). *Research* = everything else. Final exports are blocked if a research-lane model contributed.
**Evidence:** licence findings in doc 02 (NoobAI, FLUX dev-class, SANA, InsightFace restrictions).
**Falsify:** n/a (risk control). Revisit if licences change.

### D-003 · 2026-12-17 · Proposed (your stated preference)
**Decision:** No custom training before the proof-of-concept baseline report (week 9).

### D-004 · 2026-12-17 · Proposed
**Decision:** Hybrid LLMs. Hosted (Claude/GPT) for creative and critical work. Local Apache-2.0 model (Qwen3 4–8B) via llama.cpp for extraction and linting. Story memory in files.
**Falsify:** W1. If the local model's fact extraction F1 is < 0.85, move extraction to hosted as well.

### D-005 · 2026-12-17 · Proposed
**Decision:** Sub-600M generation is a time-boxed research track (S1–S5). Production uses the benchmark winner.
**Falsify:** S1–S4 decision rule (doc 03 §4.3).

### D-006 · 2026-12-17 · Proposed
**Decision:** Deterministic-first for flats, palette, lettering, layout, assembly and provenance.
**Falsify:** if deterministic flats need > 10 min/panel of manual fixing, add the region classifier or reference colouriser.

### D-007 · 2026-12-17 · Proposed
**Decision:** No knowledge-graph database. Use `facts.yaml` event logs + a fold function + embedding retrieval.
**Falsify:** continuity queries needed in practice that can't be answered in < 50 lines of code.

### D-010 · 2026-12-17 · Proposed
**Decision:** Licence rules for the two lanes (see `licences/licence-register.md`). The licence text governs over card prose. On a tag/file conflict the stricter one wins. No licence = no permission. Upstream terms are inherited.
**Effects of applying it (pass 2):**
- **Into production:** Animagine XL 4.0, PixArt-Σ 0.6B, SANA 0.6B/1.6B (subject to Gemma encoder terms), Neta Lumina, Cobra (reference colouring), SAM 2, DINOv2, DWPose, IP-Adapter (non-FaceID), ControlNet-Union-SDXL.
- **Confirmed research-only:** MangaNinja, ColorFlow, DiffSensei, Magi, OpenPose, Illustrious (no licence text).
- **Consequence:** the sub-600M track (D-005) gains a real production path. PixArt-Σ 0.6B is a candidate for local inference on the 4 GB laptop.
**Falsify / revisit:** any card or licence change, or legal advice to the contrary.

### D-009 · 2026-12-17 · Proposed
**Decision:** "Local studio, rented engine." The laptop (GTX 1650 Ti 4 GB, 7.8 GB RAM) runs Krita, Blender, studio-core, small models, SD1.5 roughs and the small training projects. Production-quality generation and all LoRA training run on an on-demand rented GPU (RTX 4090-class) via remote ComfyUI, which Krita AI Diffusion connects to as a Custom Server.
**Alternatives:** (a) everything local on SD1.5: quality ceiling too low for the brief; (b) buy hardware now: premature before the proof of concept; (c) hosted image APIs: reproducibility, ToS and licence lanes are harder.
**Evidence:** 4 GB VRAM + 8 GB RAM rules out SDXL-class offload [E]. SD1.5 fp32 ≈ 3.8 s/it on a 4 GB GTX 1650 [P, user report]. Krita custom-server connection [V].
**Falsify / revisit:** if monthly cloud spend stays > ₹3,000 for 2 months, or session start-up friction makes you skip experiments, revisit the hardware upgrade.

### D-008 · 2026-12-17 · Proposed
**Decision:** Do not use InsightFace-based identity tools (InstantID, IP-Adapter-FaceID, PuLID) in the production lane.
**Evidence:** non-commercial face-model weights [V/U]. Photo-face domain mismatch with stylised faces [E].
