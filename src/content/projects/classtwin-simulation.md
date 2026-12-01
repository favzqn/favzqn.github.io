---
title: 'ClassTwin'
kind: 'Classroom ecosystem digital twin · Agent-based simulation'
description: 'Bachelor''s thesis project: an agent-based digital twin of a university classroom that simulates a 14-week semester so education policy (class size, feedback latency, workload, tutoring) can be tested before it touches real students'
image: 'classtwin-executive_dashboard.png'
tech:
  ['Python', 'Agent-based modeling', 'NumPy', 'Pydantic', 'pandas', 'Streamlit', 'Matplotlib', 'Seaborn', 'pytest']
live: 'https://classtwin-simulation.streamlit.app'
github: 'https://github.com/favzqn/classtwin-simulation'
featured: true
priority: 3
year: '2026'
role: 'Bachelor''s thesis (Skripsi) · Universitas Widyatama'
metrics:
  - { value: '1.75', label: 'GPA point policy impact range' }
  - { value: '40', label: 'pytest tests' }
  - { value: '11', label: 'named policy scenarios' }
  - { value: '14', label: 'simulated weeks per run' }
---

## The Problem

Class size, feedback speed, assignment load, tutoring, and student background all pull on semester outcomes, and they pull against each other. Returning graded work a week sooner might beat hiring more lecturers, but nobody finds out until the policy runs on a real cohort that cannot be re-run.

Education trials are slow and ethically constrained. You cannot enroll 60 students in a deliberately terrible semester to measure the damage.

My bachelor's thesis (*Skripsi*, Universitas Widyatama, 2026) builds a level-1 digital twin of a classroom, following the [digital twin spectrum](https://doi.org/10.1109/ACCESS.2020.2970143). Thirty simulated students live through 14 weeks. Policy goes in, GPA comes out, and no student is harmed when the worst-case bundle scores 1.72.

## What I Built

Model, experiment harness, validation suite, batch runner, dashboard, live deployment.

**The agents.** Each student tracks knowledge, stress, motivation, socioeconomic status, grit, and fatigue, clamped to [0, 1] every step. A lecturer agent owns feedback delay, assignment load, and adaptivity. Mixed study groups carry peer learning between stronger and weaker students.

**The loop.** Every simulated week, each student updates in a fixed order:

```
Attendance → Assignments → Stress → Knowledge → Motivation
→ Fatigue → Satisfaction → Peer Learning → Intervention
```

After 14 weeks, `GPA = 0.7 × knowledge + 0.3 × completion_rate`, scaled to 0–4.

**The experiments.** Eleven named scenarios (baseline, large/small class, fast/slow feedback, low/high load, stress test, tutoring, SES-diverse, best-practice bundle), runnable from the CLI batch runner or the dashboard.

![ClassTwin executive dashboard: policy ROI comparison, KPIs, equity analysis](/projects/classtwin-executive_dashboard.png)

<div class="shot-row">
  <a href="/projects/classtwin-scenario_comparison.png" target="_blank" rel="noopener">
    <img src="/projects/classtwin-scenario_comparison.png" alt="Scenario comparison chart: GPA by policy scenario" loading="lazy" />
    <span class="img-caption">Every policy scenario against baseline</span>
  </a>
  <a href="/projects/classtwin-stress_over_time.png" target="_blank" rel="noopener">
    <img src="/projects/classtwin-stress_over_time.png" alt="Student stress trajectories across the 14-week semester" loading="lazy" />
    <span class="img-caption">Stress trajectories across 14 weeks</span>
  </a>
</div>

## Architecture

```mermaid
flowchart TB
    CFG["SimulationConfig<br/>(Pydantic, JSON-serializable)"] --> CM["ClassroomModel<br/>14-week loop"]
    CM --> SA["StudentAgent × N<br/>knowledge · stress · motivation<br/>SES · grit · fatigue"]
    CM --> LA["LecturerAgent<br/>feedback delay · load · adaptivity"]
    CM --> SG["Study Groups<br/>peer learning, mixed formation"]
    SA --> WK["Weekly aggregates"]
    LA --> WK
    SG --> WK
    WK --> GPA["End-of-semester GPA<br/>0.7·knowledge + 0.3·completion"]
    CM --> OUT["CSV / JSON exports"]
    OUT --> VIZ["Matplotlib figures"]
    OUT --> APP["Streamlit dashboard"]
    CM --> T["pytest · 40 tests"]
```

CLI to figure:

```mermaid
flowchart LR
    A["python -m src.experiments.runner"] --> B["scenarios.py<br/>11 named configs"]
    B --> C["ClassroomModel.run"]
    C --> D["seeded NumPy RNG"]
    D --> E["per-week state tables"]
    E --> F["summary.json"]
    E --> G["students.csv / class_weekly.csv"]
    G --> H["viz/plots.py"]
    H --> I["publication figures"]
    C --> J["Streamlit app<br/>live dashboard"]
```

Module layout:

```
src/
├── config.py                # SimulationConfig (Pydantic)
├── model/
│   ├── agents.py            # StudentAgent, LecturerAgent
│   ├── classroom_model.py   # orchestration engine
│   └── dynamics.py          # pure-function update rules
├── experiments/
│   ├── scenarios.py         # named scenario configs
│   └── runner.py            # batch runner + CLI
├── viz/plots.py             # Matplotlib figures
└── app/streamlit_app.py     # interactive dashboard
tests/test_simulation.py     # 40 tests
data/example_run/            # pre-generated, reproducible results
docs/skripsi/                # full thesis (Indonesian)
```

Three decisions hold the design together. Update rules live in `dynamics.py` as pure functions, so the model orchestrates while the rules compute, and clamp tests stay trivial. Config round-trips through JSON, so the same config with the same seed reproduces a bit-identical run. Every number on this page comes from a pinned seed and a checked-in `config.json`.

## Results

Eleven scenarios, one semester each:

| Policy Scenario | GPA (0–4) | Failure Rate | vs Baseline |
|---|---|---|---|
| **Best-practice bundle** (0-wk feedback + low load + tutoring) | **3.47** | 0% | +0.46 |
| Immediate feedback (0-wk delay) | 3.17 | 0% | +0.16 |
| Small class (15 students) | 3.17 | 0% | +0.16 |
| **Baseline** (30 students, 1-wk delay) | **3.01** | 0% | — |
| Heavy workload (3 assignments/wk) | 2.72 | 6.7% | −0.30 |
| Large class (60 students) | 2.32 | 10% | −0.70 |
| Slow feedback (4-wk delay) | 2.22 | 30% | −0.79 |
| **Worst case** (60 students + overload + slow feedback) | **1.72** | 90% | −1.30 |

Best-to-worst spread: 1.75 GPA points.

Feedback latency turned out to be the strongest lever in the model. Cutting delay from 4 weeks to 0 adds 0.79 GPA; halving class size adds 0.16. The cheap intervention (return graded work faster) beats the expensive one (hire more lecturers).

<div class="shot-row">
  <a href="/projects/classtwin-gpa_distribution.png" target="_blank" rel="noopener">
    <img src="/projects/classtwin-gpa_distribution.png" alt="GPA distribution comparison across scenarios" loading="lazy" />
    <span class="img-caption">GPA distributions: baseline vs intervention vs worst case</span>
  </a>
  <a href="/projects/classtwin-dropout_timeline.png" target="_blank" rel="noopener">
    <img src="/projects/classtwin-dropout_timeline.png" alt="Cumulative dropout timeline across the semester" loading="lazy" />
    <span class="img-caption">Dropout accumulates late, in weeks 9–13</span>
  </a>
</div>

The Campus Board tab breaks every scenario down by SES quartile:

![SES equity analysis: outcomes by socioeconomic quartile](/projects/classtwin-ses_equity.png)

## Validation

Six layers guard every published number:

| Test | What it checks |
|---|---|
| **Determinism** | Same seed → bit-identical output |
| **Clamp** | All agent state stays in [0, 1]; GPA in [0, 4] |
| **Scenario ordering** | Higher load ≤ lower load GPA; higher delay ≥ higher stress |
| **Config round-trip** | JSON serialize → deserialize → identical run |
| **Convergence** | Confidence intervals narrow as N grows; N = 30 sufficient |
| **Face validity** | All effect directions match published literature |

A one-at-a-time sensitivity sweep (`run_oat20.py`) varies each input parameter across 20 steps and checks that no result depends on one lucky parameter value.

```mermaid
flowchart LR
    A[Fixed seed] --> B[Same config]
    B --> C[Bit-identical run]
    D[Property tests] --> E["state ∈ [0,1]"]
    F[Ordering tests] --> G["load↑ ⇒ GPA↓"]
    H[OAT sweep] --> I["20 steps / parameter"]
    I --> J{Results stable?}
    J -->|yes| K[Publish numbers]
    J -->|no| L[Revisit dynamics]
```

## Dashboard

Live at **[classtwin-simulation.streamlit.app](https://classtwin-simulation.streamlit.app)**. Three tabs: Simulator (every parameter adjustable, results update in real time), Campus Board (executive summary, policy ROI, SES equity), Deep Dive (topic mastery heatmap, at-risk list, dropout timeline).

<div class="shot-row">
  <a href="/projects/classtwin-attendance_over_time.png" target="_blank" rel="noopener">
    <img src="/projects/classtwin-attendance_over_time.png" alt="Attendance curves across scenarios" loading="lazy" />
    <span class="img-caption">Attendance: slow feedback bleeds the room by week 12</span>
  </a>
  <a href="/projects/classtwin-at_risk_comparison.png" target="_blank" rel="noopener">
    <img src="/projects/classtwin-at_risk_comparison.png" alt="At-risk student counts by scenario" loading="lazy" />
    <span class="img-caption">At-risk headcount, the number an advisor acts on</span>
  </a>
</div>

## Tech Stack

| Library | Purpose |
|---|---|
| NumPy | seeded RNG, array math |
| Pydantic | config validation + JSON serialization |
| pandas | per-week state tables, CSV export |
| Matplotlib / Seaborn | publication-quality figures |
| Streamlit | interactive dashboard |
| pytest | 40-test suite |

## What I Learned

Agent-based modeling paid off where aggregates failed. Average GPA hides the 10% who fail; per-agent state showed those students collapse in weeks 9–13, after the intervention window closed.

Ordering properties ("more load never raises GPA") caught two sign bugs that unit tests with hand-picked numbers missed.

Reproducibility cost one seed and a serializable config. Every number on this page re-derives with `python -m src.experiments.runner baseline`.

The thesis ships inside the repo at `docs/skripsi/`, and `CITATION.cff` plus a BibTeX entry make the work citable.

## Links

- **Live dashboard**: [classtwin-simulation.streamlit.app](https://classtwin-simulation.streamlit.app)
- **Source**: [github.com/favzqn/classtwin-simulation](https://github.com/favzqn/classtwin-simulation)
- **Cite**: `@mastersthesis{fauzan2026classtwin, ...}` (see `CITATION.cff`)
