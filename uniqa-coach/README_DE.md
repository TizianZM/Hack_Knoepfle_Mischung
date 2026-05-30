# Knöpflemischung — UNIQA AI-Guided Conversion Coach

Zero One Hack_01 — Insurance AI Track
Team: Paul Feuerstein, Tizian Zimmermann

Repository:
https://github.com/gj96ktmqg9-cmd/Hack_Knoepfle_Mischung

---

## TL;DR for Judges

This project is a working prototype of an AI-guided Conversion Coach for UNIQA's online health insurance funnel.

It does **not** replace the insurance chatbot.
It answers a different question:

> When should the system intervene, and what intervention should it show?

The prototype combines:

* behavioral risk detection
* persona-aware decision logic
* deterministic funnel simulation
* intervention strategy comparison
* automated reporting
* test suite
* Streamlit dashboard

Headline simulation result:

| Metric                         |   Value |
| ------------------------------ | ------: |
| Baseline conversion            |   5.74% |
| Persona-aware coach conversion |  13.84% |
| Relative uplift                | +141.1% |
| Precision                      |   93.5% |
| Recall                         |   87.1% |
| Annoyance rate                 |    4.1% |

Important: These are **simulation results**, not production claims. The system is a controlled evaluation framework for comparing intervention strategies.

---

## What This Project Demonstrates

The UNIQA funnel currently treats all users identically. Our hypothesis is that different users abandon for different reasons and therefore require different interventions.

Examples:

* Franz is digital-first and comparison-oriented.
* Judith has strong purchase intent but needs reassurance.
* Peter is easily overwhelmed and needs simple guidance.

The coach detects behavioral signals such as:

* long dwell time
* price hover patterns
* repeated tariff changes
* back navigation
* cancel-hover behavior
* final price increase

It then chooses an intervention using one of three strategies:

* `price_only`
* `trust_only`
* `persona_aware`

---

## Scope Handling

The project follows the Insurance AI track scope.

In scope:

* Private doctor tariffs
* Start
* Optimal
* Myself only
* Online-purchasable journey

Out of scope:

* Hospital path
* Other persons
* Opt. Plus
* Premium

Out-of-scope users are routed to:

```text
advisor_exit
```

and are never counted as online conversions.

---

## Repository Structure

```text
.
├── README.md
├── README_DE.md
├── requirements.txt
│
├── src/
│   ├── coach.py
│   ├── decision_layer.py
│   ├── detection_layer.py
│   ├── events.py
│   ├── metrics.py
│   ├── personas.py
│   ├── persona_bots.py
│   ├── persona_classifier.py
│   ├── simulator.py
│   └── dashboard.py
│
├── experiments/
│   ├── run_report.py
│   ├── run_baseline.py
│   ├── run_coach.py
│   ├── run_demo_output.py
│   ├── run_lvl_2_variants.py
│   └── run_personas.py
│
├── tests/
│   ├── test_decision_layer.py
│   ├── test_report_output.py
│   ├── test_scope_routing.py
│   ├── test_simulation.py
│   └── test_persona_classifier.py
│
├── outputs/
│   └── results.json
│
└── docs/
    ├── Report.md
    ├── validation.md
    ├── results_analysis.md
    └── hypotheses.md
```

If your repository does not contain `docs/`, the markdown files can also remain in the project root.

---

## Setup

### 1. Clone

```bash
git clone https://github.com/gj96ktmqg9-cmd/Hack_Knoepfle_Mischung.git
cd Hack_Knoepfle_Mischung
```

### 2. Create environment

Optional but recommended:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If imports fail during tests, run commands with:

```bash
PYTHONPATH=.
```

---

## Quick Judge Commands

### Run all tests

```bash
PYTHONPATH=. pytest -v
```

Expected result:

```text
8 passed
```

If `test_persona_classifier.py` is included:

```text
10 passed
```

---

### Generate full result report

```bash
PYTHONPATH=. python experiments/run_report.py
```

Expected output:

```text
outputs/results.json
```

This file contains:

* baseline conversion
* coach conversion
* uplift
* persona-level metrics
* strategy comparison
* drop-off distribution
* intervention quality metrics

---

### Run strategy comparison

```bash
PYTHONPATH=. python experiments/run_lvl_2_variants.py
```

This compares:

```text
baseline
price_only
trust_only
persona_aware
```

Use this to verify that the project is not only comparing "coach vs no coach", but also different intervention logics.

---

### Run baseline-only simulation

```bash
PYTHONPATH=. python experiments/run_baseline.py
```

Shows funnel exits without coach intervention.

---

### Run coach simulation

```bash
PYTHONPATH=. python experiments/run_coach.py
```

Shows funnel exits with coach intervention.

---

### Run demo output

```bash
PYTHONPATH=. python experiments/run_demo_output.py
```

This prints example journeys for different personas and shows:

* observed behavior
* detected risk signals
* selected intervention
* advisor handoff or online continuation

---

### Launch dashboard

First generate results:

```bash
PYTHONPATH=. python experiments/run_report.py
```

Then launch:

```bash
streamlit run src/dashboard.py
```

The dashboard visualizes:

* baseline vs coach conversion
* funnel drop-offs
* persona-level conversion
* strategy comparison
* intervention precision / recall / annoyance

---

## Recommended Evaluation Path for Judges

If you only have 5 minutes:

```bash
pip install -r requirements.txt
PYTHONPATH=. pytest -v
PYTHONPATH=. python experiments/run_report.py
streamlit run src/dashboard.py
```

Then open the dashboard and inspect:

1. Overall Results
2. Drop-offs
3. Personas
4. Strategies
5. Intervention Quality

If you only have 2 minutes:

```bash
PYTHONPATH=. python experiments/run_demo_output.py
```

This shows the core logic without opening the dashboard.

---

## Main Results

| Metric          | Baseline | Persona-Aware Coach |
| --------------- | -------: | ------------------: |
| Conversion      |    5.74% |              13.84% |
| Relative uplift |        - |             +141.1% |
| Annoyance rate  |        - |                4.1% |
| Precision       |        - |               93.5% |
| Recall          |        - |               87.1% |

---

## Persona Results

| Persona | Baseline | Persona-Aware | Relative Uplift |
| ------- | -------: | ------------: | --------------: |
| Franz   |    4.85% |        13.40% |         +176.3% |
| Judith  |    8.21% |        17.24% |         +110.0% |
| Peter   |    4.27% |         9.86% |         +130.9% |

Important finding:

> Persona-aware intervention performs best overall, but not for every persona. Peter performs better with simpler price-focused guidance.

This is an important product insight: more personalization is not always better.

---

## Architecture

```text
JourneyEvent
    ↓
DetectionLayer
    ↓
DecisionLayer
    ↓
ConversionCoach
    ↓
JourneySimulator
    ↓
Metrics + Dashboard
```

Optional production-oriented extension:

```text
Behavior Signals
    ↓
PersonaClassifier
    ↓
DetectionLayer
    ↓
DecisionLayer
    ↓
Intervention
```

The simulation uses known personas as ground truth. The included `persona_classifier.py` demonstrates how a future production version could infer persona hypotheses from observed behavior.

---

## Key Source Files

| File                                | Purpose                                 |
| ----------------------------------- | --------------------------------------- |
| `src/events.py`                     | Defines behavioral events in the funnel |
| `src/detection_layer.py`            | Converts behavior into risk signals     |
| `src/decision_layer.py`             | Chooses the intervention                |
| `src/coach.py`                      | Combines detection and decision         |
| `src/personas.py`                   | Defines Franz, Judith, Peter            |
| `src/simulator.py`                  | Runs deterministic journeys             |
| `src/metrics.py`                    | Measures precision, recall, annoyance   |
| `src/dashboard.py`                  | Streamlit dashboard                     |
| `experiments/run_report.py`         | Generates `outputs/results.json`        |
| `experiments/run_lvl_2_variants.py` | Compares intervention strategies        |
| `experiments/run_demo_output.py`    | Prints demo journeys                    |
| `tests/`                            | Automated validation                    |

---

## Validation and Limitations

This project is a simulation-based prototype.

What is grounded in challenge material:

* persona structure
* major funnel stages
* known drop-off points
* scope rules
* online vs advisor routing logic

What is simulated:

* behavioral clickstream signals
* risk score weights
* intervention impact multipliers
* intervention outcomes

What we can claim:

* The framework compares intervention strategies reproducibly.
* Persona-aware intervention performs best in this controlled simulation.
* Different personas react differently to interventions.
* The architecture is suitable for later validation with real telemetry.

What we do not claim:

* A guaranteed real-world conversion uplift of 141.1%.
* Production readiness.
* Perfect representation of customer behavior.

---

## Test Coverage

The automated tests cover:

* scope routing
* low-risk vs high-risk detection
* decision layer behavior
* deterministic simulation
* report generation
* optional persona classifier behavior

Run:

```bash
PYTHONPATH=. pytest -v
```

---

## Dependencies

See:

```text
requirements.txt
```

Minimal dependencies:

```text
pytest
streamlit
pandas
```

---

## Troubleshooting

### `ModuleNotFoundError: No module named 'src'`

Run commands with:

```bash
PYTHONPATH=.
```

Example:

```bash
PYTHONPATH=. pytest -v
```

Or create package markers:

```bash
touch src/__init__.py
touch tests/__init__.py
```

### Dashboard says `outputs/results.json` missing

Run:

```bash
PYTHONPATH=. python experiments/run_report.py
```

Then restart:

```bash
streamlit run src/dashboard.py
```

---

## Submission Notes

This repository includes:

* full source code
* setup instructions
* dependency list
* reproducible experiments
* tests
* dashboard
* validation notes
* results analysis
* hypothesis validation

The reported improvements are simulation results and should be interpreted as controlled strategy-comparison outcomes, not as production forecasts.

---

## Team

Team Knöpflemischung
Zero One Hack_01 — Insurance AI Track

* Paul Feuerstein — Backend, Simulation, Evaluation, Dashboard
* Tiziano Zimmermann — Product Development, Logic Design, Research
