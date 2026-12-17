# 3. Target Career Comparison

You listed 22 job titles. This document sorts them into three groups by **how realistic each is for you within about 24 months**, starting from a B.Tech in CSE (Data Science), about 2.5 years of backend and applied-AI experience, and about 10 h/week of study. The realism ratings are mine [R], reasoned from doc 2.

## Tier 1 — Realistic within 6–18 months, with focused preparation

| Role | Why it is realistic | Main gap |
|---|---|---|
| **Backend SDE II** | Direct continuation of your current work. Indian SDE II loops target roughly your experience level. | Independent DSA, LLD, HLD and concurrency |
| Platform / Infrastructure Engineer | Docker, Kubernetes and CI/CD are already in your profile | Linux internals, networking, Go helps |
| Applied AI / GenAI Engineer | You already ship RAG, agents and LLM apps | Evaluation rigour, fine-tuning, depth beyond APIs |
| MLOps Engineer | Backend plus Kubernetes plus ML | Serving, model monitoring, pipelines |

## Tier 2 — Realistic within 12–24 months, but only with a portfolio that proves it

| Role | What the portfolio must prove |
|---|---|
| Systems Software / Performance Engineer | A C++ systems project (storage engine or server) with benchmarks and profiling |
| Distributed Systems Engineer | Your own Raft or replicated key-value store, plus serious HLD skills |
| **ML Systems Engineer** | Inference optimisation (ONNX, quantisation, batching), profiling, and a serving system you built |
| Computer Vision Engineer | A trained and evaluated detector or segmenter that is deployed, plus classical CV and camera geometry |
| Edge AI Engineer | A quantised model running within a latency budget on constrained hardware, in C++ |
| **Robotics Software Engineer** (startups, fleet and backend side) | ROS 2 plus C++ plus a simulated robot that navigates. Fleet-management backends are the easiest way into robotics companies |
| Embedded Software Engineer | C, a microcontroller project, RTOS and protocols. This needs hardware, so it comes later in your plan |

## Tier 3 — Usually needs a master's or PhD, or years of specialised experience

| Role | Barrier |
|---|---|
| AI Research Engineer (frontier labs) | Publications or an MS/PhD are typical; extremely competitive |
| Robot Learning Engineer | Mostly MS/PhD; RL and imitation learning research experience |
| Robotics Perception Engineer (top firms) | An MS is often preferred; SLAM and geometry depth |
| Autonomous Systems / Controls | Control-theory depth that is usually gained in a master's |
| Simulation Engineer (physics engines) | Numerical methods, physics and C++ depth |
| Humanoid companies (Figure, Agility, Boston Dynamics) | US work authorisation plus a specialised track record |

## The bridge roles where your experience counts most [R]

1. **ML Systems / ML Platform Engineer.** Backend skill applied to ML infrastructure. This is the strongest overlap you have today.
2. **Robotics backend / fleet / cloud robotics engineer.** Companies such as warehouse-AMR firms (GreyOrange, Addverb, Ati Motors, Unbox Robotics in India; Mujin in Japan) need ordinary backend engineers who understand robots. *Which companies have openings right now is unverified; check this in the JD sampling.*
3. **Edge AI Engineer.** This is where ML Systems, C++ and embedded work meet. It is a natural second move after (1).

**Recommended path [R]:** SDE II first (your stated priority; it secures your income and seniority). Then move to ML Systems or robotics-backend roles from that stronger position. A master's abroad (doc 15) is the lever for Tier 3.

The alternative is to jump directly into a junior robotics role. That costs you seniority and salary, and Indian robotics salaries at entry level are typically below backend pay [Est, to verify in JD sampling].

## Competency levels used in all checklists

0 no familiarity · 1 basic concepts · 2 implements with guidance · 3 implements independently · 4 production-quality build and debug · 5 designs and optimises complex systems.

## SDE II job-readiness checklist (the primary target)

You are ready when all of these are true, **verified by an assessment, not by self-rating**:

- [ ] **DSA (L3):** solves 2 of 2 unseen LeetCode mediums in 45 min, talking through the reasoning, at least 70% of the time over 10 mock sessions.
- [ ] **LLD (L3):** builds a working, tested design (for example a rate limiter, an elevator system or a splitwise clone) in 90 min, and justifies each pattern it uses.
- [ ] **HLD (L3):** runs a 45-minute design (news feed, chat, payment system) covering requirements, estimates, API, data model, scaling, consistency and failure modes.
- [ ] **Concurrency (L3):** explains the Java Memory Model basics, happens-before, deadlock conditions, and when to use `ConcurrentHashMap`, locks or atomics. Builds a thread pool.
- [ ] **Backend depth (L4):** can explain database indexes (B-tree vs LSM), transaction isolation levels, connection pooling, idempotency keys, retries with backoff, and the outbox pattern, with examples from your own work.
- [ ] **Project (L4):** one systems project (Project A) with a README, benchmarks and architecture diagram that you can defend for 30 minutes.
- [ ] **Behavioural:** 6 STAR stories from your current job, with measurable impact.
- [ ] **Mock interviews:** at least 3 with humans (peers or Pramp-style platforms), not only AI.

Checklists for the other roles (Systems, AI/ML, CV, Robotics, Embedded, Edge AI) come in doc 17, written before each of those tracks begins.
