# Licence Register

**Snapshot date:** 2026-12-17 (licence pass 2: official model cards, LICENSE files and README licence sections, read directly).
**Not legal advice.** Re-check before any commercial publication, because licences and card tags change.

**Rules adopted (decision D-010):**
1. **The licence text governs, not the card prose.** "Intended for research purposes only" appears as boilerplate on the SDXL, PixArt-Σ and SANA cards, while their licences permit commercial use.
2. **When a tag and a LICENSE file conflict, the stricter one governs** until the author clarifies (e.g. ColorFlow: HF tag MIT vs LICENSE "academic non-commercial").
3. **No licence file = no permission** (default copyright). Example: DiffSensei code.
4. **Derivatives inherit upstream terms.** A fine-tune of an OpenRAIL++-M model carries its use restrictions. A Gemma text encoder carries the Gemma Terms of Use.
5. Every model in `studio-core` gets `lane: production | research` and a link to this register.

## Generation base models

| Model | Licence (as read) | Commercial weights | Commercial outputs | Lane | Evidence |
|---|---|---|---|---|---|
| SDXL base 1.0 | CreativeML OpenRAIL++-M (2023-07-26) | Yes, with use restrictions (Attachment A) | Yes. "Licensor claims no rights in the Output" | **Production** | HF card + LICENSE.md |
| Animagine XL 4.0 | OpenRAIL++-M "without any modifications or additional restrictions" | Yes | Yes | **Production** | HF card |
| Illustrious-XL v1.0 / v2.0 | Tag only (`sdxl-license` / `creativeml-openrail-m`), no text. Early release: Fair AI Public License | Unclear | Unclear | Research | HF cards |
| NoobAI-XL | Bans any commercialisation incl. generated products | No | No (per its terms) | Research | HF card (pass 1) |
| PixArt-Σ (0.6B) | CreativeML OpenRAIL++-M | Yes, with use restrictions | Yes | **Production candidate** | HF card |
| SANA 1.6B, SANA1.5 1.6B | Apache-2.0 (current cards). Older tag: NVIDIA Open Model License. Encoder: Gemma-2-2B-IT under Gemma Terms + Prohibited Use Policy | Yes (both licences allow it) | Yes (NVIDIA OML claims no rights in outputs) | **Production candidate** (check the exact repo you download + Gemma terms) | HF cards; NVIDIA OML page (v. 24 Oct 2025) |
| SANA 512px (old) | CC BY-NC-SA 4.0 | No | – | Research | pass 1 |
| Neta Lumina | Apache-2.0 (official card) | Yes | Yes | **Production candidate** (upstream Lumina-Image-2.0 + Gemma terms still to read) | HF card |
| Z-Image / Z-Image-Turbo (6B) | Apache-2.0 | Yes | Yes | **Production** | HF cards |
| FLUX.2 klein 4B / 4B Base | Apache-2.0 | Yes | Yes | **Production** | BFL blog + HF (pass 1) |
| FLUX.2 klein 9B, FLUX.2 dev, FLUX.1 Kontext dev | FLUX Non-Commercial | No | klein 9B v2.1 text allows commercial outputs. Kontext unclear | Research | pass 1 |
| Qwen-Image / Edit-2509/2511 / Layered | Apache-2.0 | Yes | Yes | **Production** | HF cards (pass 1) |

## Conditioning and adapters

| Model | Licence | Lane |
|---|---|---|
| IP-Adapter (h94, non-FaceID) | Apache-2.0 (image encoders: OpenCLIP, to check) | **Production** |
| IP-Adapter-FaceID, InstantID, PuLID | Code Apache, but depend on InsightFace models (non-commercial) | Research |
| ControlNet-Union-SDXL (xinsir) | Apache-2.0 | **Production** |
| StoryDiffusion | Code Apache-2.0 (uses your base weights) | **Production** (code) |

## Comic-specific research

| Project | Licence | Lane |
|---|---|---|
| **Cobra** (colourisation) | **Apache-2.0** code and weights. Base PixArt-α (OpenRAIL++-M) | **Production candidate** |
| MangaNinja | CC BY-NC 4.0 (code). Weights card not read | Research |
| ColorFlow | Tencent Academic Software Licence ("academic non-commercial use only"), conflicting HF tag MIT | Research |
| DiffSensei | No licence file for code. MangaZero annotations MIT, images not distributed | Research (reading only) |
| Magi / Magiv2 | Personal, research, non-commercial, not-for-profit | Research |
| Manga109-s | Commercial ML use OK with attribution, no redistribution | **Production** (structure models) |
| Manga109 (full) | Academic non-commercial | Research |

## Vision tools

| Tool | Licence | Lane |
|---|---|---|
| SAM 2 | Apache-2.0 (code + checkpoints) | **Production** |
| DINOv2 | Apache-2.0 (code + main weights). XRay-DINO / Cell-DINO non-commercial | **Production** |
| DWPose | Apache-2.0 code. HF weights tagged Apache-2.0 (empty card) | **Production** (weakly documented) |
| MMPose / RTMPose | Apache-2.0 code. Per-model weights unverified | Code production. Weights: check |
| OpenPose (CMU) | Non-commercial research only | **Research. Never in production.** |
| Depth Anything V2 | Small: Apache-2.0. Base/Large/Giant: CC BY-NC 4.0 | Small = **Production** |
| Anime2Sketch | MIT (code). Weights not separately licensed | Production (assumed MIT, U) |
| MangaLineExtraction (HF port) | MIT | **Production** |

## Language models
| Model | Licence | Lane |
|---|---|---|
| Qwen3 family | Apache-2.0 | **Production** |
| Gemma 4 | Apache-2.0 | **Production** |
| Gemma 2 / 3 | Gemma Terms of Use (derivatives inherit) | Usable as an encoder inside SANA/Neta. Avoid distributing fine-tunes |

## Still to read
Full NVIDIA OML text · Gemma Terms of Use · Lumina-Image-2.0 · PixArt-α card (Cobra base) · MangaNinja and DiffSensei HF weight cards · MMPose per-model weights · Anime2Sketch weights · OpenCLIP encoders used by IP-Adapter.
