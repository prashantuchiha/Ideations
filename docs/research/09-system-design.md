# 09 — Software System Design (high-level v1)

*The low-level design (full API contracts, migrations) is written **after** the proof of concept, when we know which workflows actually repeat. This document fixes the shape and the decisions.*

## 1. Extend, plug in, or build standalone?

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| Standalone app (FastAPI + React + own canvas) | full control | rebuilding a painting app is months of work and a worse canvas than Krita | **No** (for now) |
| **Extend existing tools: Krita (+ AI Diffusion plugin) + ComfyUI + Blender, glued by a Python core** | best canvas, layers, node ecosystem, 3D. Little UI work. | three apps to learn. Integration via files and APIs. | **Yes** |
| Custom ComfyUI nodes | new models and steps live where the GPU work runs | ComfyUI API churn | Yes, for model steps |
| Krita Python plugin (own) | panel/registry panel inside the canvas | Krita API learning curve | Later (month 4+) |
| FastAPI + small web UI | story and registry browsing, review queues | extra surface | Only when the CLI hurts |

**Why not microservices:** one user, one GPU. A single Python process plus ComfyUI's own queue is enough.

## 2. Components

```
┌──────────────────────────────── Your laptop ────────────────────────────────┐
│                                                                              │
│  Krita (canvas, layers) ◄──── AI Diffusion plugin ────► ComfyUI server ◄──┐  │
│     ▲   (later: own Krita plugin: panel/registry docker)   (GPU, queue)   │  │
│     │ .kra files                                            ▲  custom     │  │
│     │                                                       │  nodes      │  │
│  studio-core (Python library + CLI `studio`)  ──────────────┘ (HTTP/WS)   │  │
│   ├─ registry     characters, locations, palettes, refs (YAML+files)      │  │
│   ├─ story        world bible, chapters, facts fold, continuity lint      │  │
│   ├─ board        panel JSON, schema validation, linters                  │  │
│   ├─ stage        Blender headless runner (bpy) → pose/depth/mask passes ─┘  │
│   ├─ jobs         job records, provenance, seeds, model hashes             │
│   ├─ qa           identity verifier, ΔE palette, nearest-neighbour audit   │
│   ├─ letter       balloon layout & rendering                               │
│   ├─ assemble     vertical scroll composition + export slicing             │
│   └─ llm          adapters: hosted (Claude/GPT API) + local (llama.cpp)    │
│                                                                            │
│  Storage: git repo (text, YAML, JSON, small refs) + content-addressed     │
│  blob store for images/models (DVC or plain sha256 dirs) + SQLite index   │
└────────────────────────────────────────────────────────────────────────────┘
          ▲ occasional: cloud GPU box (same ComfyUI workflows + training scripts)
```

## 3. Cross-cutting requirements → mechanisms

| Requirement | Mechanism |
|---|---|
| Independent model replacement | Each step = ComfyUI workflow template with typed inputs/outputs. The model is a parameter. |
| GPU memory management | ComfyUI's model management + **sequential loading** policy. studio-core never loads image models itself (except small QA models, CPU-capable). |
| Job queue / failure recovery | ComfyUI queue + `jobs` table with status. Idempotent jobs keyed by input hash, so a crash re-runs only missing outputs. |
| Reproducibility | Store workflow JSON, model sha256, LoRA sha256, seed, sampler and package versions per output. |
| Caching | Content-addressed outputs: same inputs hash → reuse. Cached latents and embeddings for training. |
| Model / dataset versioning | sha256 manifest. DVC if blobs exceed a few GB or are shared across machines. |
| Non-destructive editing | AI never writes to human layers. Outputs are new layers or files. |
| Human review checkpoints | `status` per panel stage: proposed → approved / rejected (with reason). Rejections are training signal. |
| Chapter version history | git for text and JSON. Image blobs immutable by hash. Chapter = manifest of blob hashes. |

## 4. Data model (SQLite index; files remain the source of truth)

```sql
CREATE TABLE asset (            -- every image/model/file blob
  sha256 TEXT PRIMARY KEY, path TEXT, kind TEXT,  -- image|lora|model|kra|blend
  width INT, height INT, created_at TEXT);

CREATE TABLE asset_provenance (
  sha256 TEXT REFERENCES asset, origin TEXT,      -- human|ai|ai_edited|3d_render|external
  licence_id TEXT, rights_train INT, rights_commercial_out INT,
  source_uri TEXT, evidence_uri TEXT, notes TEXT);

CREATE TABLE model (
  sha256 TEXT PRIMARY KEY, name TEXT, family TEXT, params_b REAL,
  licence_id TEXT, lane TEXT CHECK (lane IN ('production','research')));

CREATE TABLE panel (
  id TEXT PRIMARY KEY, chapter TEXT, scene TEXT, ord INT,
  spec_json TEXT,                                 -- the storyboard JSON (doc 07)
  stage TEXT, status TEXT);                       -- stage: board|rough|line|flat|shade|fx|letter|final

CREATE TABLE job (
  id TEXT PRIMARY KEY, panel_id TEXT, stage TEXT, workflow_sha TEXT,
  inputs_hash TEXT, params_json TEXT, seed INT, status TEXT,
  vram_peak_mb INT, seconds REAL, created_at TEXT, error TEXT);

CREATE TABLE job_output (job_id TEXT, sha256 TEXT, layer_name TEXT);
CREATE TABLE job_model  (job_id TEXT, model_sha TEXT, weight REAL);

CREATE TABLE review (
  id INTEGER PRIMARY KEY, panel_id TEXT, stage TEXT, output_sha TEXT,
  verdict TEXT, reasons TEXT, correction_minutes REAL, reviewer TEXT, at TEXT);

CREATE TABLE character_version (               -- resolved from registry YAML
  character_id TEXT, version_id TEXT, valid_from TEXT, valid_to TEXT,
  palette_json TEXT, lora_sha TEXT, centroid_path TEXT);
```

The **production-lane guard**: a final export fails if any contributing `job_model.model_sha` has `lane='research'`.

## 5. Interfaces (first cut)

- **CLI:** `studio panel new`, `studio stage render <panel>`, `studio gen <panel> --stage rough --variant A`, `studio review <panel>`, `studio qa chapter ch001`, `studio assemble ch001 --platform canvas`.
- **ComfyUI:** `POST /prompt` with templated workflow JSON, and the websocket for progress (official server API [K]).
- **LLM adapter:** `complete(messages, schema=None) -> json|text` with providers `anthropic`, `openai`, `llamacpp`. Structured output is validated with Pydantic.

## 6. Repository layout (proposed)

```
studio-core/          python package (src/studio/...), tests/
workflows/            ComfyUI JSON templates (versioned)
comfy_nodes/          custom nodes
blender/              staging scripts, rigs, location .blend (LFS/DVC)
projects/<series>/    story/, registry/, chapters/<ch>/panels/, exports/   ← per manhwa, so the studio is reusable
docs/                 research, decisions, experiments
```

## 7. Tech choices, evaluated (not assumed)

| Tech | Decision | Reason |
|---|---|---|
| Python 3.11+, PyTorch | yes | ecosystem |
| Diffusers / PEFT | yes for training and scripted experiments | readable reference implementations, which suits learning |
| ComfyUI | yes for inference | fastest support for new models, Krita integration |
| Krita AI Diffusion | yes | layer-native, free |
| Blender (bpy headless) | yes | staging |
| FastAPI / React | later, if needed | avoid premature UI |
| SQLite | yes | single user, zero-ops |
| FAISS / sqlite-vec | sqlite-vec first, FAISS if >1M vectors | simplicity |
| llama.cpp | yes for local LLMs | GGUF quantisation, Windows support |
| ONNX Runtime | for small QA models on CPU/DirectML | frees the GPU |
| MLflow | later (>20 runs) | JSON logs first |
| DVC | when blobs exceed ~5 GB or two machines are involved | otherwise sha256 dirs |

## 8. Testing strategy
- Unit tests for deterministic code (assembly, linters, palette, provenance guard): test-first.
- Golden-image tests with tolerance for deterministic image ops.
- Workflow smoke tests: run each ComfyUI template at 512 px, 4 steps on CI-less local runs.
- The **benchmark suite** (doc 14) is the integration test for quality.

## 9. Windows notes
Develop in native Windows Python or WSL2. Prefer native for GPU tools (ComfyUI and Krita run natively). WSL2 suits training scripts. Keep paths relative and use `pathlib` everywhere.
