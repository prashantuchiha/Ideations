# 2. Industry and Job Market Analysis

## What this document is, and is not

This document does **not** give you percentages such as "73% of robotics jobs require C++". I have not systematically coded a few hundred real job descriptions (JDs) in this session, and inventing frequencies would break the "do not invent job requirements" rule in your brief. It contains three things instead:

1. A **provisional qualitative matrix**, built from verified sample postings and interview reports (cited) plus well-established industry patterns. Every cell is a judgement and should be read as such.
2. **Hard, verified facts** about barriers: visas, exams and degrees.
3. A **sampling method and template**, so that over weeks 1–4 you (with my help) code about 120 real JDs and turn the matrix into real counts. Reading 120 JDs is itself useful career research, and takes about 3 h in total.

## A. Provisional skill matrix [R]

Legend: ●●● = in most postings for this role · ●● = common · ● = occasional or company-specific · – = rare

| Skill | Backend SDE II | Systems / Infra | AI/ML (applied) | ML Systems / MLOps | CV Engineer | Robotics SW | Embedded SW | Edge AI |
|---|---|---|---|---|---|---|---|---|
| Java | ●●● (India) | ● | – | ● | – | – | – | – |
| Python | ●● | ●● | ●●● | ●●● | ●●● | ●●● | ● | ●●● |
| C++ | ● | ●● | ● | ●● | ●●● | ●●● | ●●● | ●●● |
| C | – | ●● | – | – | ● | ●● | ●●● | ●● |
| Go | ●● (startups) | ●●● | – | ●● | – | – | – | – |
| Rust | ● | ●● (growing) | – | ● | – | ● | ● | ● |
| DSA interviews | ●●● | ●●● | ●● | ●● | ●● | ●● | ●● | ●● |
| LLD / OOP design | ●●● | ●● | ● | ●● | ● | ●● | ● | ● |
| Distributed systems / HLD | ●●● | ●●● | ● | ●●● | – | ● | – | – |
| Concurrency / multithreading | ●● | ●●● | – | ●● | ● | ●●● | ●●● (RTOS) | ●● |
| Linux / OS internals | ●● | ●●● | ● | ●● | ● | ●●● | ●●● | ●●● |
| Databases (usage) | ●●● | ●● | ●● | ●● | – | ● | – | – |
| Kubernetes / cloud | ●● | ●●● | ●● | ●●● | ● | ● | – | ● |
| PyTorch | – | – | ●●● | ●●● | ●●● | ●● | – | ●● |
| CUDA / GPU | – | ● | ● | ●● | ●● | ● | – | ●● |
| ONNX / TensorRT / quantisation | – | – | ● | ●● | ●● | ● | – | ●●● |
| OpenCV / classical CV | – | – | ● | – | ●●● | ●● | – | ●● |
| ROS 2 | – | – | – | – | ● | ●●● | ● | ● |
| Linear algebra / 3D geometry | – | – | ●● | ● | ●●● | ●●● | ● | ●● |
| Probability / state estimation | – | – | ●● | – | ●● | ●●● | ● | ● |
| Control theory | – | – | – | – | – | ●● | ●● | – |
| Hardware protocols (I2C, SPI, CAN) | – | – | – | – | – | ●● | ●●● | ●● |
| Master's degree commonly "preferred" | – | – | ●● | ● | ●● | ●● | ● | ● |

### What the matrix says [R]

- **The skills that pay off across the most roles** are C++, Linux/OS internals and concurrency, plus Python. All three are already part of SDE II and Systems preparation, which is why they are your bridge into robotics, embedded and edge AI.
- **Java is a local strength, not a bridge.** It dominates India backend hiring, but almost no robotics or edge job asks for it. Keep it as your interview language for SDE II and do not deepen it beyond that.
- **Go and Rust are mostly found in infra and cloud.** They are worth learning only if you move toward infra or platform work. Postpone them.

## B. Verified facts about the hiring process

### India, SDE II interviews [E]

Candidate reports from 2026 (Microsoft, Amazon, Meesho, Kotak) describe a consistent loop: **DSA, plus an LLD / machine-coding round, plus an HLD round**. LLD rounds probe SOLID principles and pattern selection (for example State or Strategy). HLD rounds probe trade-offs such as push vs pull feeds and caching strategy. Candidates repeatedly say DSA alone is not enough, and that concurrency, idempotency and fault tolerance matter. Reported experience levels ranged from about 3 to 4.5 years. These are anecdotes, not official criteria. Sources: doc 20, §Jobs.

### Robotics software entry [E]

The postings sampled list **C++ (C++14/17+) and ROS 2** as core requirements. Entry-level postings (0–2 years) exist and often count academic or personal ROS projects as experience, including Indian startups such as EyeROV. A bachelor's degree in CS, electronics or EE is accepted, while some specialist roles ask for a master's in robotics.

### Japan [E]

English-language job boards list hundreds of Japan software roles open to English speakers: TokyoDev showed 138 listings and Japan Dev 277 at search time. However, many of those listings still say "Japanese required", and recruiter guides say most of the general market expects business-level Japanese (N2 or above). Treat English-only roles as a **real but competitive niche**.

### China [E]

A Category B work permit normally needs a **bachelor's degree plus at least 2 years of relevant full-time experience after graduation**. You graduated in 2024, so you would meet this around mid-2026 onwards, provided your experience counts as relevant. Graduates of Chinese universities have waiver routes, which makes studying in China a back door into work there.

### Germany [E]

The EU Blue Card salary minimum for 2026 is **€50,700, or €45,934.20 for shortage occupations and recent graduates**. From 1 January 2027 these rise to **€53,100 and €48,108.60**. IT counts as a shortage occupation. A German master's resets you to the "recent graduate" threshold and also qualifies you for an 18-month job-seeker permit after you graduate. Verify that permit before relying on it.

### Singapore, remote, and the named companies

The named robotics companies (Boston Dynamics, Figure, Agility and similar) hire overwhelmingly in the US and require US work authorisation. They are not a realistic target from India within 24 months, except through a US master's [R]. Singapore's Employment Pass (COMPASS framework) and remote-international employers are not yet verified here. That is in the next research batch.

## C. Method to build the real matrix (weeks 1–4)

1. **Sample.** For each of the 8 role columns, take about 15 recent JDs: India (about 5), Japan (about 3), Germany (about 3), Singapore or remote (about 2), and China (about 2, via LinkedIn CN or company pages). That gives about 120 JDs. Include at least 4 of the companies you named per role and at least 5 startups.
2. **Sources.** LinkedIn Jobs, company career pages, Wellfound, TokyoDev / Japan Dev, Instahyre / Cutshort (India), and robotics job boards (ROS Discourse jobs category, robotics-specific boards).
3. **Coding.** For each JD, record each skill as `required`, `preferred` or absent, along with years of experience, degree, language and visa notes. Use the template [`jd-sample-template.csv`](jd-sample-template.csv).
4. **Analysis.** Once filled in, I compute the frequency per role and region and replace section A with real counts, noting the sample size and dates.
