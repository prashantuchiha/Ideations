# 4. Engineering Skill Dependency Graph

Solid arrows mean "you need a working version of A before B is productive". The rule is **working** depth, not complete depth. Projects pull in prerequisites just in time.

```mermaid
flowchart LR
  subgraph F[Foundations]
    LA[Linear algebra<br/>vectors, matrices, eigen]
    CALC[Calculus<br/>multivariable, chain rule]
    PROB[Probability & stats]
    DM[Discrete math & graphs]
    MECH[Mechanics<br/>force, torque, rotation]
    CIRC[Circuits & signals]
  end
  subgraph CS[Core CS]
    C[C / C++ & memory]
    ARCH[Computer architecture<br/>caches, memory hierarchy]
    OS[Operating systems<br/>processes, threads, sync]
    NET[Networking<br/>TCP/IP, HTTP]
    DSA[DSA]
    DB[Database internals]
  end
  subgraph SE[Software / Systems]
    CONC[Concurrency]
    LLD[LLD / OOP design]
    DIST[Distributed systems / HLD]
    PERF[Performance engineering]
  end
  subgraph AI[AI / ML]
    ML[Classical ML]
    DL[Deep learning]
    CV[Computer vision<br/>+ camera geometry]
    GEN[Transformers / GenAI]
    MLSYS[ML systems<br/>serving, ONNX, quantisation, CUDA]
  end
  subgraph ROB[Robotics / Embedded]
    MCU[Microcontrollers<br/>GPIO, PWM, ADC, I2C/SPI/UART]
    RTOS[RTOS / embedded Linux]
    KIN[Kinematics<br/>frames, transforms, IK]
    CTRL[Control<br/>PID, state-space, LQR, MPC]
    EST[State estimation<br/>Kalman, sensor fusion]
    ROS[ROS 2]
    NAV[Localisation, mapping, SLAM, planning]
    RL[Robot learning<br/>RL, imitation, VLA]
  end

  DM --> DSA
  C --> ARCH --> OS
  C --> OS
  OS --> CONC --> DIST
  NET --> DIST
  DSA --> DB
  OS --> DB --> DIST
  LLD --> DIST
  ARCH --> PERF
  CONC --> PERF

  LA --> ML
  CALC --> ML
  PROB --> ML
  ML --> DL --> CV
  DL --> GEN
  DL --> MLSYS
  PERF --> MLSYS
  C --> MLSYS
  LA --> CV

  CIRC --> MCU
  C --> MCU --> RTOS
  OS --> RTOS
  LA --> KIN
  MECH --> KIN
  CALC --> CTRL
  MECH --> CTRL
  LA --> EST
  PROB --> EST
  CONC --> ROS
  C --> ROS
  KIN --> ROS
  EST --> NAV
  ROS --> NAV
  CV --> NAV
  CTRL --> RL
  DL --> RL
  NAV --> RL
  MLSYS --> EDGE[Edge AI]
  RTOS --> EDGE
  CV --> EDGE
```

## Highest-leverage nodes (unlock the most downstream nodes) [R]

| Node | Unlocks | Your status |
|---|---|---|
| **C/C++ and memory** | Architecture, OS, performance, ML systems, MCU, ROS 2, Edge AI | Gap: **priority 1** |
| **OS + concurrency** | SDE II, distributed systems, ROS 2, RTOS | Gap: **priority 1** (also an SDE II requirement) |
| **Linear algebra (applied)** | ML, CV, kinematics, state estimation | Working knowledge: refresh just in time |
| Probability | ML, state estimation, SLAM | Working knowledge: refresh before Kalman filters |
| Deep learning internals | CV, GenAI, ML systems, robot learning | Partly there: one from-scratch project closes it |

## Sequential vs parallel

- **Strictly sequential:** C/C++ → OS/concurrency → ROS 2. Linear algebra → kinematics → motion planning. Probability → Kalman filter → SLAM. Circuits → microcontrollers.
- **Safely parallel** (different mental muscles, so interleaving helps): DSA practice ‖ any project. Japanese ‖ everything. Maths refreshers ‖ the coding project that uses them.

## Physical vs simulation-only

- **Simulation or pure software is enough for:** everything in CS, SE and AI; kinematics and IK; motion planning; ROS 2 basics; Nav2; MuJoCo control; robot learning.
- **Physical hardware is required for:** circuits, microcontroller peripherals, real-time timing, motor control with real friction and noise, sensor calibration, and debugging with a multimeter or logic analyser.
- **Order for you [R]:** simulation first (your choice, and sensible on your budget). The first hardware arrives at Project B, about month 6–8.

## Topic classification (summary)

1. **Foundational:** C/C++ and memory, OS, networking, DSA, applied linear algebra, probability.
2. **Essential professional (SDE II):** LLD, HLD and distributed systems, concurrency, databases, testing, observability, cloud.
3. **Specialisation:** ML systems, CV, ROS 2, kinematics, control, embedded and RTOS.
4. **Advanced research:** SLAM internals, MPC, diffusion and flow models, VLA models, sim-to-real.
5. **Curiosity, timeboxed:** compilers, Rust, thermodynamics, Laplace-domain control beyond basics, humanoids.
