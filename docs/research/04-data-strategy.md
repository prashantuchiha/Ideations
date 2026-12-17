# 04 — Dataset Acquisition, Licensing and Preprocessing Architecture

*Not legal advice. Every "permitted" below is a reading of published terms, dated December 2026, to be re-read before relying on it.*

## 1. The core finding

**No dataset was found that licenses professionally made, full-colour Korean webtoon art for
training models whose weights or outputs you may later use commercially.** Publicly readable and
purchased chapters do not carry training rights. Korea's own guidance (Korea Copyright Commission,
2026) says AI training on works such as webtoons is *not automatically fair use* and needs prior
review, with market impact as a key factor [V, secondary report].

Your realistic data sources, in order of value:

1. **Your own work**: drawings, roughs, corrections, and approved AI-assisted panels with their layers.
2. **Commissioned layered files** from artists, under a written licence that explicitly covers ML training and commercial use of the resulting weights and outputs.
3. **Your own 3D renders** (Blender), which give perfect pose, depth, normal and segmentation labels.
4. **Outputs of permissively licensed models**, used as synthetic teacher data. The model licence must allow output use. Apache-2.0 models do.
5. **Manga109-s** for structure-level models (panels, balloons, B/W line priors). Commercial ML use is allowed with attribution and no redistribution [V].
6. **Public-domain comics** (e.g. pre-1929 US comic strips, Golden Age comics confirmed public domain). Useful for *layout and lettering* research only, since the style does not match [K].

## 2. Dataset survey

| Dataset | Content | Training allowed? | Commercial weights/outputs? | Verdict |
|---|---|---|---|---|
| Manga109 (full) | 109 JP B/W volumes + annotations | Academic only [V] | No [V] | Research lane |
| **Manga109-s** | 87 volumes | Yes [V] | **Yes, with attribution, no redistribution** [V] | **Use** for detectors and layout |
| MangaZero (DiffSensei) | 43k pages, 427k panels [V] | [U] | [U] (sourced from published manga) | Avoid until terms are read |
| Manga109Story | Derived from Manga109 [V] | inherits | inherits | Research |
| Magi datasets | annotations | personal/research/non-commercial [V] | No | Research |
| AI-Hub (Korea) webtoon-related sets | various | Requires application. Terms not found [U]. AI-Hub also restricts access by nationality and organisation for some sets [U]. | [U] | **Open question Q-D1.** Read the specific dataset page. |
| Danbooru2023/2024 | 5M+ scraped illustrations | Dataset licence shifts liability to user and requires honouring opt-outs [V]. Artist consent not established [V]. | ethically and legally risky | **Exclude from own training** |
| Public-domain comics | US PD strips and books | Yes (if truly PD) | Yes | Niche use |
| Openly licensed art (CC0 / CC-BY on Wikimedia, OpenGameArt) | mixed | CC0 yes, CC-BY with attribution [K] | yes per licence | Small, style-mismatched. Use for backgrounds and props only. |

## 3. Publication platforms and AI (affects what "transparent" must mean)

| Platform | AI policy found | Status |
|---|---|---|
| Tapas | Help-centre article: "AI generated content is not allowed" [V, undated page] | Re-check. Possibly incompatible. |
| WEBTOON CANVAS | No AI-specific rule found in cached Community Policy (25 Nov 2025) or Terms (6 Jan 2026). AI used for an opt-in translation programme. WEBTOON says comic visuals won't train AI [V] | [U]. Read the full current policy and ask creator support before publishing. |
| Pixiv | Mandatory self-labelling of AI-generated works. Banned on Requests and FANBOX [V] | Usable with label |

**Copyright (US) [V]:** human authorship required. Prompts alone are generally insufficient.
Human-made portions, selection, arrangement and modification can be protected (USCO Part 2, Jan 2025).
**India and Korea [U]:** open question Q-L3. Practical implication: **keep provenance per layer**
(human / AI / AI-edited-by-human). It serves honest disclosure and any future copyright claim.

## 4. Artist commissions: when, what and roughly how much

**Not before the proof of concept** (per your instruction). Commission only if the proof of concept shows that
a stage, likely line-art cleanup or shading style, cannot reach quality without real paired examples.

**What to buy:** *process files*, not finished art. Ask for one PSD/KRA per panel with separate rough,
clean line, flats, shadow, light/FX and background layers. **The contract must explicitly grant**:

- ML training rights
- commercial use of resulting model weights and outputs
- no obligation to credit the model's outputs as the artist's work (but credit the artist for the dataset)
- a non-exclusive licence

Many artists refuse ML training. Ask openly and price it fairly.

**Quantity [E]:**
- Style LoRA or shading adapter: 40–150 high-quality layered panels is a common practical range for LoRA-scale adaptation [K/E].
- Line-cleanup model: 200–500 rough/clean pairs, augmented.

**Price [E, needs a market check]:** commissioned webtoon panels with layers vary enormously by artist
and region, from roughly $15 to $80+ per panel, and more with an ML-rights premium. 60 panels ≈
$900–4,800 (≈ ₹80k–4.2 lakh). That is well above the monthly cloud budget, so it is a
deliberate later decision. A cheaper first option is **paying an artist for 10–20 "correction
passes" on your own AI-assisted panels**. That provides real before/after pairs *in your style*.

## 5. Preprocessing pipeline (for any image collection you are permitted to use)

```
ingest ──► provenance gate ──► dedupe ──► quality filter ──► structure ──► annotate ──► pair-make ──► split ──► version
  │            │                 │            │               │              │              │            │          │
 files     licence record     pHash +     blur/size/      panels,        pose, depth,   rough/line,   by series/  DVC or
 + meta    REQUIRED or        embedding   JPEG artefact   order,         masks, palette, line/flat,   character/  content-
           rejected           near-dup    score           balloons,      captions,      flat/shade    artist      hashed store
                                                          characters     char-IDs
```

| Step | Method | Tool / model (production lane) |
|---|---|---|
| Provenance gate | Every file needs `{source, licence_id, rights: [train, commercial_weights, commercial_outputs], evidence_uri, acquired_at}`. No record, no entry. | SQLite table `asset_provenance` |
| Dedupe | Perceptual hash (pHash/dHash) for exact and near copies. Embedding cosine (DINOv2/SigLIP) for crops and variants. | imagehash, FAISS |
| Quality filter | resolution, Laplacian variance (blur), JPEG blockiness, aesthetic score (optional) | OpenCV |
| Panel detection and order | Vertical scroll: gutter detection by row-projection of near-uniform colour rows (**deterministic, works well for webtoons [E]**). Pages: trained detector. | own code / YOLO on Manga109-s |
| Balloons and text | Detector + OCR. Mask out for clean training targets. | own detector, PaddleOCR/manga-ocr [U licence] |
| Characters | Detect → embed → cluster → human names clusters | detector + DINOv2 + HDBSCAN |
| Foreground/background | SAM 2 prompted by character boxes | SAM 2 |
| Line extraction | Anime2Sketch / MangaLineExtraction (MIT) | – |
| Pose | RTMPose/DWPose (validate on stylised anatomy) | – |
| Depth | Depth Anything V2 **Small** (Apache) | – |
| Palette | k-means in **OKLab** per segment → palette slots | own code |
| Captions | VLM captions in a fixed schema (shot, angle, characters, expression, lighting) | hosted VLM or local Qwen-VL [U licence per version] |
| Reference pairs | Same character ID, different panel → (ref, target) pairs | from clusters |
| Split | **Group split** by series/artist (external data) and by *character* and *chapter* (own data). Never random by image. | – |

## 6. Making supervised pairs from finished art, and where it breaks

| Target task | Synthetic input from finished panel | How it fails vs a real artist workflow |
|---|---|---|
| Rough → clean line | Extract line art → degrade (jitter, overdraw strokes, gaps, blur, construction-line overlays) | Real roughs have **different structure**: construction circles, multiple searching lines, wrong proportions the inker *fixes*. Synthetic degradation only teaches *cleaning*, not *correcting*. |
| Line → flats | Line (extracted) + flats from colour quantisation per segment | Extracted lines include colour-boundary edges that are not in real line art. Shading leaks into "flats". |
| Flats → shaded | Quantised flats → original | Shadow shape is entangled with painterly texture. Model may learn texture, not form. |
| Pose → character | Pose estimated on panel → panel | Pose estimators trained on photos misread stylised proportions. Missing hands and occlusion. |
| Ref → consistent character | Two crops of the same character | Requires reliable identity clusters. Errors teach identity mixing. |
| Masked → reconstructed | Random/semantic masks | Fine. Standard inpainting pairs. |
| Low-res → high-res | Downsample with realistic degradations | Fine. Standard. |
| Scene description → composition | VLM captions ↔ layout boxes | Captions describe *what*, rarely *why*. Learns cliché compositions. |

**This is why your own layered process files are worth more than any scraped dataset.** Every
Krita file you finish becomes a perfect (rough, line, flats, shade, final) tuple. The studio must
**save layers with stable names from day one** (see [09](09-system-design.md)).

## 7. Dataset sizing [E]

| Purpose | Size | Notes |
|---|---|---|
| Character LoRA | 15–40 curated images per character per costume version | Variety of angles and expressions matters more than count [K] |
| Style LoRA | 50–300 images | consistent style only |
| Small line-cleanup net | 2k–10k pairs (synthetic) + 100–500 real | real pairs used for fine-tune and test |
| Panel/balloon detector | Manga109-s scale (~thousands of pages) + 200 own webtoon screens | – |
| Identity verifier | 50–200 crops per character + hard negatives | grows with series |
| Benchmark suite | 60–100 fixed panels | frozen. Never trained on. |

## 8. Memorisation and originality tests

1. **Nearest-neighbour audit:** for every generated panel, retrieve top-k from (a) any training set we used and (b) a reference set of commercial manhwa you *own copies of* (used only for checking, never training). Flag if DINOv2 cosine > τ (calibrate τ on known near-duplicates) or pHash distance < d.
2. **Prompt-extraction probe:** prompt base models with famous series and character names. If they reproduce recognisable characters, add those to a negative list and never use those names in prompts.
3. **LoRA overfit check:** generate held-out poses. If outputs copy training images (high SSIM to a training image), reduce steps or rank.
4. **Human review** of flagged cases, logged in the decision log.
