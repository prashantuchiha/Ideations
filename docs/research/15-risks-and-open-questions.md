# 15 — Risk Register and Open Questions

## Risk register
Likelihood (L) and Impact (I): 1–5.

| ID | Risk | L | I | Mitigation | Owner / trigger |
|---|---|---|---|---|---|
| R1 | Scope overload at 6–8 h/week causes burnout or no output | 4 | 5 | Narrow critical path. Evidence gates. "No feature without repeated pain" rule. | Weekly review: if 2 weeks pass with no deliverable, cut scope |
| R2 | Character identity drift across chapters | 4 | 5 | Layered strategy (doc 06), verifier, regional generation | PoC C1–C3 |
| R3 | Licence of a chosen model changes or is misread | 3 | 5 | Lane system, licence snapshot per model (copy of text + date), 2 production candidates | Before any publication |
| R4 | Platform bans or penalises AI-assisted comics | 3 | 4 | Track policies. Human share of work rises over time. Disclosure. Pixiv-style labelling. | Re-check before launch |
| R5 | Weak copyright protection of AI-heavy panels | 4 | 3 | Human-authored story, layout, roughs, and edits. Per-layer provenance. | Ongoing |
| R6 | "Generic AI look" despite pipeline | 3 | 4 | Style guide, detail budget, flats/shading discipline, own line work, art-direction exploration | Month-4 review |
| R7 | Local GPU insufficient (**confirmed: GTX 1650 Ti 4 GB, 7.8 GB RAM**), so dependence on cloud sessions; costs creep; friction of starting pods discourages experimentation | 5 | 3 | D-009 local studio + rented engine. Small pod volume. Stop pods. ₹ log per session. One-command pod start script. RAM upgrade. Desktop GPU only if the proof of concept shows cloud is the bottleneck. | Monthly cost review |
| R14 | GTX 16-series fp16 NaN/black-image quirk wastes debugging time | 4 | 1 | Default to fp32 locally. Test the VAE separately. | Week 1 |
| R8 | AI dependence slows drawing growth | 3 | 4 | No-AI pieces, tutor loop, tracing rules, human-share metric | Monthly |
| R9 | Unconsented training data inherited from base models; memorisation | 3 | 3 | No scraped data in own fine-tunes, NN audit, negative prompt list | Each LoRA |
| R10 | Tool churn (ComfyUI/Krita plugin/model APIs) breaks workflows | 4 | 2 | Pin versions per project. Workflow JSON in git. Smoke tests. | On upgrade |
| R11 | Small-model track consumes time without production value | 3 | 2 | Time-box (≤25% of AI track). Treat as learning, judge by the decision rule (doc 03 §4.3). | Month 5 |
| R12 | Story sprawl (pantheons, politics) before chapter 1 exists | 3 | 3 | World-building only "as needed for the next 3 chapters" + a parking-lot file | Writing reviews |
| R13 | Windows-specific tooling issues (CUDA, WSL2, paths) | 3 | 2 | Native first. WSL2 only for training. Documented env set-up. | Week 1 |

## Open questions

### Needs your input
- **Q-H1:** ~~Exact GPU, VRAM, RAM~~ → GTX 1650 Ti 4 GB, 7.8 GB RAM (answered 2026-12-17). Laptop: Acer Nitro 5 (2020, likely AN515-55: 2 SO-DIMM slots, max 32 GB). C: has >100 GB free. RAM confirmed: 8 GB, **1 of 2 slots used**, 2933 MT/s. **Still open:** confirm the exact model from the sticker before buying RAM.
- **Q-H2:** ~~Drawing tablet?~~ None yet. Will buy later. Plan: paper + phone scan for months 1–2, entry-level pen tablet around week 6–8 (doc 12).
- **Q-S1:** Working title and the 1-page premise (for proof-of-concept character and scene choices).
- **Q-S2:** Are you comfortable with the proof-of-concept scene being *non-canon* (a test scene), so as not to burn real story beats?

### Research still to do (next pass)
- **Q-L1:** ~~Read licence texts~~ **Mostly done (pass 2, 2026-12-17)**, see `docs/licences/licence-register.md`. **Remaining:** full NVIDIA OML text, the Gemma Terms of Use (SANA/Neta Lumina text encoder), the Lumina-Image-2.0 upstream licence, the MangaNinja and DiffSensei HF weight cards, PixArt-α base (for Cobra), MMPose per-model weight licences, and the Anime2Sketch weights.
- **Q-L2:** Full text of the current WEBTOON CANVAS Community Policy and Uploading Guidelines. Current Tapas policy date and wording.
- **Q-L3:** Copyright status of AI-assisted works in **India** (and Korea, if publishing there). Ask a qualified lawyer before monetising.
- **Q-D1:** AI-Hub (Korea) webtoon-related datasets: availability to non-Korean individuals and terms for derived weights.
- **Q-M1:** Do FLUX.2 klein 4B / Z-Image work with ControlNet-style pose and depth control in ComfyUI today, and at what quality? (Affects Variant B design.)
- **Q-M2:** Which pose estimator works best on stylised manhwa anatomy? (Measure in Month 2.)
- **Q-M3:** Is there a permissively licensed DiT under 1B suitable for the small-model production track? If not, SD1.5-class remains the nearest option.
- **Q-A1:** Typical rates for layered webtoon panel commissions with ML-training rights (artist survey, later).

### Assumptions currently made (to verify)
- A1: 7 h/week average is sustainable.
- ~~A2: The laptop has an NVIDIA GPU with ≥6 GB~~ Refuted: 4 GB. See D-009.
- A3: Exchange rate ₹88/$ for cost estimates.
- A4: The proof of concept will show identity as the biggest bottleneck (it may instead be hands, action or composition).
