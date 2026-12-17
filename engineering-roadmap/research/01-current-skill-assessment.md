# 1. Current Skill Assessment

The levels follow the 0–5 scale from your brief: 0 = no familiarity, 1 = basic concepts, 2 = can implement with guidance, 3 = can implement independently, 4 = production-quality, 5 = can design and optimise complex systems independently.

**Status: provisional.** Every rating below is my estimate from your self-description. None has been measured yet. The week-1 diagnostics at the end of this document replace these guesses with evidence. Self-ratings usually come out about one level too high wherever AI-assisted coding has been doing the hard part. You named that risk yourself.

## Estimated profile

| Area | Estimated level | Why | Confidence |
|---|---|---|---|
| Java / Spring Boot backend | 3 | Professional use | Medium |
| Python (Flask, FastAPI) | 3 | Professional use | Medium |
| REST API design | 3 | Professional use | Medium |
| SQL / PostgreSQL / MongoDB (usage) | 3 | Professional use | Medium |
| Database **internals** (indexes, MVCC, WAL) | 1 | Not mentioned | Low |
| Docker / Kubernetes / CI/CD | 2–3 | Professional use; depth unknown | Low |
| DSA, solved independently | 2 | Your own statement: "need to strengthen, rely on AI" | Medium |
| Low-level design (OOP, SOLID, patterns) | 2 | Not mentioned; an SDE II gate | Low |
| High-level / distributed system design | 1–2 | Not mentioned | Low |
| Concurrency (threads, locks, memory model) | 1–2 | Not mentioned | Low |
| OS / networking internals | 1 | Typical of a CS degree without practice since | Low |
| C / C++ | 1 | Not mentioned | Low |
| ML fundamentals (classical) | 2 | Data-science specialisation | Medium |
| Deep learning (LSTM, GRU, Transformers) | 2 | Used them; implementing from scratch not confirmed | Medium |
| LLM apps / RAG / agents | 3 | Professional use | Medium |
| Computer vision applications | 2 | Professional use; depth unknown | Low |
| Linear algebra / calculus / probability | 2 | "Working knowledge" | Medium |
| Electronics / embedded | 0 | Your own statement | High |
| Robotics (kinematics, control, ROS) | 0 | Your own statement | High |
| Japanese / Mandarin | 0 | Your own statement | High |

## What this means [R]

1. **Your strongest asset is professional backend experience plus applied AI.** That pairing maps directly onto *ML Systems / ML Platform / Applied AI Engineer*. It also makes *robotics fleet and backend infrastructure* a realistic first way into robotics.
2. **Your most career-limiting gap for SDE II is not knowledge. It is independent problem solving under time pressure**: DSA and LLD without AI. This is fixable in about 3–4 months of disciplined practice at 3–4 h/week [Est].
3. **The biggest gap for robotics and embedded work is C/C++ and systems fundamentals**, not maths. C++ is also an SDE-systems skill, so it is the highest-overlap investment you can make.
4. **Your maths is good enough to start projects now.** Refresh it just in time, alongside the project that needs it.

## Week-1 diagnostics (do these before trusting this document)

Rule: no AI assistance, no autocomplete beyond basic IDE features, timed, and log your results in the tracker.

| # | Diagnostic | Time box | What it measures |
|---|---|---|---|
| D1 | Six LeetCode problems, unseen: 2 easy, 3 medium (array/hash, two-pointer, BFS/DFS on a grid, heap, interval) and 1 medium DP | 25 min easy, 40 min medium | Independent DSA level |
| D2 | LLD: design a parking lot **in code** (Java). Classes, interfaces, one design pattern, unit tests | 90 min | OOP and LLD level |
| D3 | HLD: write a one-page design for a URL shortener at 10k writes/s. Cover the API, data model, partitioning, caching and failure modes | 60 min | System design level |
| D4 | Concurrency: a Java bounded blocking queue using `wait/notify` or `ReentrantLock` + `Condition`, with a test that uses multiple producers and consumers | 60 min | Concurrency level |
| D5 | Maths: derive the gradient of MSE loss for linear regression by hand, compute the eigenvalues of a 2×2 matrix, and compose two 2D rotation + translation matrices | 45 min | Maths readiness |
| D6 | NumPy: a 2-layer MLP with manual backprop on a toy dataset. Loss must go down | 90 min | Whether DL is understood beyond the framework |

### How to read your results

- D1: fewer than 3 of 6 solved means DSA gets 3 h/week in Phase 1. 5 of 6 or more means 1.5 h/week of maintenance.
- D2 / D3: if the design works but you cannot explain the trade-offs, you are at level 2. Plan on 2 h/week of LLD/HLD.
- D6: if you could not finish, the ML side track starts with the NumPy fundamentals project (doc 15, Phase 2).
