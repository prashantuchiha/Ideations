# 15. Integrated Plan: 12 Months (+ 18–24 Month Outlook)

**Main track:** Backend/Systems SDE II. **Side track:** C++ → ML Systems → Robotics (simulation first). **Language:** Japanese only.
Calendar: Month 1 = January 2027.

## How the 10 hours are split (not equally, on purpose) [R]

| Block | Months 1–4 | Months 5–9 | Months 10–12 |
|---|---|---|---|
| DSA (no AI) | 3.0 h | 1.5 h (maintenance) | 2.0 h (interview sprint) |
| LLD / HLD / concurrency | 1.5 h | 1.0 h | 2.0 h |
| C++ & systems project (Project A) | 2.5 h | 1.0 h (wrap-up) | — |
| ML systems / robotics side track (Projects B, C) | — | 3.5 h | 2.0 h |
| Maths, just in time | 0.5 h | 0.5 h | — |
| Japanese | 2.0 h | 2.0 h | 1.5 h |
| Weekly review + tracker + buffer | 0.5 h | 0.5 h | 0.5 h |

**Weekly shape:** Mon–Thu 1 h each (DSA or Japanese, which fit in short blocks), Saturday 3.5 h (deep project work), Sunday 2 h (design practice, then 30 min review). Japanese also gets 15 min of Anki every day, counted in its 2 h.

### What changes at other time budgets

- **5 h/week:** drop the side track entirely until SDE II is done. Japanese is limited to Anki maintenance (kana plus vocabulary). The timeline is roughly ×2.
- **15 h/week:** add the ML side track from month 3 and bring Project B forward to month 4.
- **20 h/week:** not recommended alongside a job, fitness and creative work. If you have a 20 h period (for example between jobs), spend the extra on projects, not on new subjects.

### Flexibility rules

- **Minimum viable week** (heavy work, illness): 4 h made up of 3 DSA problems, daily Anki, and 1 h of project work. This keeps the habit and your spaced-repetition queue alive. Never skip Anki completely, because a missed week becomes a pile of overdue reviews.
- **Every 6th week is a deload week** at about 6 h, used only for review and catching up. No new material.
- **If a topic stalls for 2 weeks**, cut its scope rather than extending the deadline. Write down what was cut in the tracker.

---

## Phase 0: Exploration (Weeks 1–4, January 2027)

| Week | Do | Output |
|---|---|---|
| 1 | Week-1 diagnostics D1–D6 (doc 1). Upgrade RAM to 16 GB if you can (check the slot type for your Nitro model; DRAM prices have been volatile). Set up a dual boot with Ubuntu 24.04. | Measured skill levels |
| 2 | JD sampling: about 60 JDs coded with the template. Hiragana with a mnemonic chart plus Anki. Start LeetCode by pattern (arrays/hashing). | Half the matrix |
| 3 | Next 60 JDs. Katakana. C++ setup (CMake, gdb, sanitizers); run *Learn C++* chapters 1–6 as a self-check. | Full matrix → I update doc 2 |
| 4 | **Master's decision** (see below). Choose the Project A design (KV store). Re-plan from the real data. | Locked Phase 1 plan |

**Postponed on purpose:** robotics, embedded, hardware purchases, Mandarin, Rust, Go, GenAI theory.

## Phase 1: Foundations (Months 2–4, February–April)

**Goal:** SDE II core skills at level 2→3, and C++ systems work at level 1→2.

- **DSA:** pattern-based practice (NeetCode 150 ordering or similar), with a progressive-hint protocol: 25 min alone, then hint 1, then hint 2, then the approach. After seeing a solution, re-solve it from scratch 3 days later. Target about 90 problems.
- **Concurrency and OS:** *Operating Systems: Three Easy Pieces* (free), the concurrency and persistence chapters. In Java, build a thread pool and a bounded queue.
- **LLD:** one design per week in code, with tests.
- **Project A, part 1:** a **persistent key-value store in C++**: in-memory map → write-ahead log → SSTables → compaction (a small LSM tree), plus a TCP server with a thread pool. Every component touches OS (files, fsync, mmap), concurrency, networking, data structures and DB internals. It is directly defensible in SDE II and Systems interviews.
- **Japanese:** kana done, then Genki I chapters 1–4 (or *Minna no Nihongo*), Anki core vocabulary, and the first 100 kanji.
- **Maths:** none yet, except what D5 showed you need.

**Phase 1 exit assessment:** 60% or more on unseen mediums in a timed mock. The KV store survives a crash test (kill -9 mid-write → it recovers). One LLD in 90 min. A Hiragana/katakana reading speed check.

## Phase 2: Practical development (Months 5–10, May–October)

- **Project A, part 2:** benchmarks (YCSB-style workload), `perf` and flamegraph profiling, one optimisation (bloom filter or block cache), plus a write-up with an architecture diagram. **Then stop.** Do not let it grow forever.
- **HLD:** one design per week. *Designing Data-Intensive Applications* (DDIA) chapters 1–9, then distributed-systems lectures (MIT 6.5840) with **Raft labs as a stretch goal**.
- **Side track, Project C (ML systems, about 3.5 h/week):**
  1. A NumPy MLP and CNN from scratch (if D6 showed the need), then a small Transformer in PyTorch (Karpathy's *Zero to Hero*).
  2. Train a small detector (for example YOLO fine-tuning on Colab or Kaggle GPUs, since your 4 GB card is fine for inference but tight for training). Export to ONNX, then INT8 quantisation, then a **C++ inference server** with batching. Benchmark latency against accuracy.
  This combines your backend, AI and new C++ skills, and it is the core of the ML Systems and Edge AI story.
- **Side track, start of Project B (month 8–10):** buy the first hardware, about ₹1,500–2,500 [Est] for an ESP32 dev board, IMU (MPU-6050 class), breadboard and jumpers, plus a basic multimeter. Stream IMU data over Wi-Fi to a backend (your strength), store it, and show it on a live dashboard. Doc 10 will price this properly before then.
- **Maths, just in time:** linear algebra (3Blue1Brown, *Essence of Linear Algebra*) before Transformers; probability refresh before detector evaluation (precision/recall, mAP).
- **Japanese:** Genki I done, then Genki II begins. Sit **JLPT N5 in December 2027** (registration is usually around August–September in India; verify the dates).

**Phase 2 exit assessment:** a 45-minute HLD mock with a human. Project C shows a measured latency improvement from quantisation, with an accuracy report. The ESP32 streams data that your backend stores and displays.

## Phase 3: Career transition (Months 11–12, November–December)

- Interview sprint: about 2 mocks per week, LLD and HLD under time pressure, and a review of company-specific questions.
- Resume: Project A as the systems proof, Project C as the ML-systems proof, and your current job framed around measurable impact.
- **Start applying at month 12–14** for SDE II roles, with a preference for companies that also have ML-platform or robotics teams, so an internal move is possible later.

**Expected proficiency at month 12 [Est]:** DSA, LLD and HLD at L3; C++ systems at L2–3; ML systems at L2–3; embedded at L1–2; robotics at L0–1 (only kinematics maths so far); Japanese at about N5 level.

## Months 13–24 outlook (decided at month 12, not now)

- **Project D:** ROS 2 (Jazzy on Ubuntu 24.04, supported until May 2029 and with the most tutorials; the newer LTS, Lyrical, needs Ubuntu 26.04) plus a Gazebo or Webots differential-drive robot: odometry, EKF, then Nav2 navigation. Add a Kalman filter written by you before using `robot_localization`. Your laptop can run this with 16 GB RAM, and Isaac Sim is out of reach on 4 GB VRAM.
- **Project B, part 2:** a motor with an encoder and PID speed control on the ESP32 (control theory, done physically).
- **Project F (capstone, choose at month 18):** a small physical rover (ESP32 or STM32 low-level control + Raspberry Pi high-level), running your detector, with telemetry to your backend. Every layer of the stack you described in your brief, at a small scale.
- **Postponed to 24+ months:** a manipulation arm (Project E), robot learning (Project G), VLA models, Mandarin.

---

## Master's timing

> **Update, 17 December 2026:** you chose to pursue both tracks. The calendars, programme shortlist and **revised January–May hour allocation** are in [doc 16a](16a-masters-application-plans.md). Doc 16a overrides Phase 0–1 of this plan wherever they conflict.

The original analysis is kept below for reference.

The facts [E]: the MEXT research-student round **for 2027 entry closed on 15 May 2026**. The 2028 round in India will probably open around April–May 2027 (inferred from the 2026 window; not yet announced). It needs a research plan and works best with a professor already in contact. The age limit is under 35, so you have many rounds left.

**Applying during 2027 is still possible.** What has closed is *starting in 2027 on the MEXT embassy scholarship*. Two different things can happen in 2027:

- **Apply in 2027 to start in October 2027:** Germany's winter semester (application deadlines are typically in spring–summer 2027; Indian applicants need an APS certificate first, and some engineering applicants now need the dMAT test as well) and Japanese English-taught master's programmes with October 2027 intake (Osaka, Kyushu, Tsukuba and others have published 2027 guidelines). These are mostly **self-funded**. University-recommended MEXT places exist, but their internal deadlines often fall in late 2026, so check each one.
- **Apply in 2027 to start in 2028:** the MEXT embassy round (around April–May 2027) and Germany's winter 2028 intake. This is option A below.

| Option | Pros | Cons |
|---|---|---|
| **0. Start in October 2027 (self-funded or a university scholarship)** | Fastest route to a master's | Application work (IELTS, APS, SOP, recommendation letters) would replace most study in January–April. You would leave your job within about 9 months with no SDE II switch, and the costs are significant unless you win a scholarship. |
| **A. Apply to MEXT for 2028 entry (April 2027 application)** | Earliest funded route; robotics-strong Japanese labs | Leaves about 3 months to write a credible research plan and contact professors. Conflicts with switching to SDE II, because you would leave a new job within about a year. |
| **B. SDE II first, apply for 2029 entry (2028 application)** | A stronger profile (more experience, projects, Japanese around N4). Projects C and D give your research plan real substance. | You start your master's at about 27. |
| C. Germany (TU Munich, RWTH, KIT, and others) for winter 2028 | Low tuition, English programmes, a clear route to a Blue Card | German is useful for living there and for many jobs, which would change the language plan |

**My recommendation is B,** unless a fully funded master's in Japan matters more to you than the SDE II switch. In that case, choose A and we drop the interview sprint in favour of the research plan. Tell me your choice in week 4.
