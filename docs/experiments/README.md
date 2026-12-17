# Experiment Records

One file per experiment: `EXXX-short-name.md`. Planned IDs: E000 environment baseline, E001 proof-of-concept baseline,
then C1–C3 (consistency), S1–S5 (small models), W1–W3 (writing). Mapped as they run.

## Template

```markdown
# EXXX — <name>
- **Date / status:** planned | running | done | abandoned
- **Question:** what decision does this inform? (link the D-xxx / Q-xxx)
- **Hypothesis & prediction:** ... (what result would refute it?)
- **Setup:** hardware, models (sha256 + lane), workflow JSON commit, dataset version, seeds
- **Procedure:** ...
- **Metrics:** primary / secondary
- **Results:** tables, images (links to blobs), VRAM peak, wall time, cost (₹)
- **Analysis:** what we learned, including surprises and failure cases
- **Concept notes (learning):** the ML idea behind it, in your own words
- **Decision impact:** decisions created or changed
- **Next:** ...
```
