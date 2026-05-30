# Jury Quickstart — UNIQA Conversion Coach

This file is for reviewers who want to test the project quickly.

---

## 1-Minute Smoke Test

From the repository root:

```bash
pip install -r requirements.txt
PYTHONPATH=. pytest -v
```

Expected:

```text
8 passed
```

If the optional persona-classifier tests are included:

```text
10 passed
```

---

## 3-Minute Functional Test

Generate the full report:

```bash
PYTHONPATH=. python experiments/run_report.py
```

Expected file:

```text
outputs/results.json
```

Then run the demo:

```bash
PYTHONPATH=. python experiments/run_demo_output.py
```

This should print example journeys with:

* persona
* funnel step
* detected signal
* selected intervention
* online continuation or advisor exit

---

## 5-Minute Dashboard Test

Generate results:

```bash
PYTHONPATH=. python experiments/run_report.py
```

Launch dashboard:

```bash
streamlit run src/dashboard.py
```

Open the local Streamlit URL shown in the terminal.

Recommended dashboard tabs:

1. Overall Results
2. Drop-offs
3. Personas
4. Strategies
5. Intervention Quality

---

## Full Evaluation Path

Run all experiments:

```bash
PYTHONPATH=. python experiments/run_report.py
PYTHONPATH=. python experiments/run_lvl_2_variants.py
PYTHONPATH=. python experiments/run_baseline.py
PYTHONPATH=. python experiments/run_coach.py
PYTHONPATH=. python experiments/run_demo_output.py
```

Run all tests:

```bash
PYTHONPATH=. pytest -v
```

Launch dashboard:

```bash
streamlit run src/dashboard.py
```

---

## What to Look For

### 1. Scope Handling

The project must route these paths to advisor exit:

* Hospital
* Other persons
* Opt. Plus
* Premium

Relevant test:

```bash
PYTHONPATH=. pytest tests/test_scope_routing.py -v
```

---

### 2. Detection Logic

Low-risk events should not trigger intervention.
High-risk events should trigger intervention.

Relevant test:

```bash
PYTHONPATH=. pytest tests/test_decision_layer.py -v
```

---

### 3. Reproducibility

Same seed should produce same simulation result.

Relevant test:

```bash
PYTHONPATH=. pytest tests/test_simulation.py -v
```

---

### 4. Report Generation

The reporting script should create:

```text
outputs/results.json
```

Relevant test:

```bash
PYTHONPATH=. pytest tests/test_report_output.py -v
```

---

### 5. Strategy Comparison

Run:

```bash
PYTHONPATH=. python experiments/run_lvl_2_variants.py
```

Expected strategies:

* price_only
* trust_only
* persona_aware

This demonstrates that the project compares intervention strategies, not only coach vs no coach.

---

## Expected Headline Metrics

The exact output should be deterministic with the default seed.

Expected headline values:

| Metric                   | Expected Value |
| ------------------------ | -------------: |
| Baseline conversion      |         ~5.74% |
| Persona-aware conversion |        ~13.84% |
| Relative uplift          |        ~141.1% |
| Annoyance rate           |          ~4.1% |
| Precision                |         ~93.5% |
| Recall                   |         ~87.1% |

Small differences may occur if code was modified after submission.

---

## Important Interpretation

The conversion uplift is a simulation result.

It should be read as:

> In the controlled simulation, persona-aware interventions outperform generic interventions.

It should not be read as:

> UNIQA production conversion will increase by exactly 141.1%.

The project is an experimental framework for testing intervention strategies before production validation.

---

## Troubleshooting

### Import error: `No module named src`

Use:

```bash
PYTHONPATH=. pytest -v
```

or:

```bash
PYTHONPATH=. python experiments/run_report.py
```

### Dashboard missing result file

Run:

```bash
PYTHONPATH=. python experiments/run_report.py
```

before:

```bash
streamlit run src/dashboard.py
```

### Streamlit not installed

Run:

```bash
pip install -r requirements.txt
```

---

## Short Judge Summary

This project is valuable because it implements the core architecture requested by the challenge:

```text
behavioral signals
↓
risk detection
↓
intervention decision
↓
persona-specific simulation
↓
reproducible evaluation
```

The main contribution is not the exact uplift number, but the reproducible system for comparing conversion-coaching strategies.
