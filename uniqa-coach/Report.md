# Knöpflemischung — Insurance AI (UNIQA)

## Team

* **Paul Feuerstein** — Backend, Simulation, Evaluation, Dashboard
* **Tiziano Zimmermann** — Product Development, Logic Design, Research

**Track:** Insurance AI (UNIQA)

---

# TL;DR

We built an AI-guided Conversion Coach for UNIQA's online health insurance funnel. Instead of treating every user identically, the system detects behavioral signals such as hesitation, price sensitivity, and abandonment risk and adapts its interventions based on customer personas.

Using a reproducible simulation framework with three UNIQA personas, our persona-aware strategy increased simulated conversion from 5.74% to 13.84%, representing a relative uplift of 141.1% compared to the baseline while maintaining a low annoyance rate of 4.1%.

---

# Problem

The UNIQA online funnel experiences significant abandonment at critical decision points.

The two most important drop-off stages are:

* Step 4: Initial price display
* Step 7: Final personalized price

Current funnel behavior is static and does not adapt to customer characteristics.

A highly price-sensitive comparison shopper receives the same experience as a customer primarily seeking reassurance and trust.

We decided to focus on:

* Detecting abandonment risk
* Understanding persona-specific behavior
* Delivering contextual interventions
* Measuring conversion impact through simulation

Our goal was not to build another insurance chatbot, but a decision layer that determines when and how an intervention should occur.

---

# Approach

Our solution consists of four major components:

### Persona Simulation Layer

We implemented three personas based on the UNIQA challenge material:

* Franz (Online Affine)
* Judith (Rising Hybrids)
* Peter (Service Affine)

Each persona contains distinct:

* Purchase intent distributions
* Drop-off probabilities
* Trust requirements
* Price sensitivity

---

### Detection Layer

The Detection Layer identifies behavioral signals associated with abandonment risk.

Examples include:

* Long dwell time
* Repeated tariff changes
* Back navigation
* Price-hover patterns
* Cancel-hover behavior
* Large final price increases

The output is a risk score and a set of detected signals.

---

### Decision Layer

The Decision Layer converts detected risk into interventions.

We implemented three strategies:

* price_only
* trust_only
* persona_aware

The persona-aware strategy combines behavioral signals with persona characteristics to determine the most appropriate intervention.

---

### Simulation & Evaluation Framework

A deterministic Journey Simulator executes funnel journeys.

This enables:

* Baseline vs Coach comparisons
* Persona-specific evaluation
* Strategy benchmarking
* Fully reproducible experiments

The system runs locally and produces machine-readable result files for further analysis and dashboard visualization.

---

# How to Run It

Repository:

https://github.com/gj96ktmqg9-cmd/Hack_Knoepfle_Mischung

Clone:

```bash
git clone https://github.com/gj96ktmqg9-cmd/Hack_Knoepfle_Mischung.git
cd Hack_Knoepfle_Mischung
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate results:

```bash
python experiments/run_report.py
```

Run strategy comparison:

```bash
python experiments/run_lvl_2_variants.py
```

Run tests:

```bash
python -m pytest
```

Launch dashboard:

```bash
streamlit run src/dashboard.py
```

---

# Results

## Headline Metrics

| Metric              | Value   |
| ------------------- | ------- |
| Baseline Conversion | 5.74%   |
| Coach Conversion    | 13.84%  |
| Relative Uplift     | +141.1% |
| Precision           | 93.5%   |
| Recall              | 87.1%   |
| Annoyance Rate      | 4.1%    |

---

## Persona Breakdown

### Franz

Baseline:

```text
4.85%
```

Persona-aware:

```text
13.40%
```

Relative uplift:

```text
+176.3%
```

---

### Judith

Baseline:

```text
8.21%
```

Persona-aware:

```text
17.24%
```

Relative uplift:

```text
+110.0%
```

---

### Peter

Baseline:

```text
4.27%
```

Persona-aware:

```text
9.86%
```

Relative uplift:

```text
+130.9%
```

---

## Data Source

Results are generated through our simulation framework and stored in:

```text
outputs/results.json
```

The simulator uses deterministic seeds, ensuring identical outputs for identical configurations.

---

# What Worked

### 1. Persona-Aware Interventions

The strongest result was achieved by adapting interventions to persona characteristics rather than applying a single strategy to all users.

Franz showed particularly strong improvements, indicating that contextual interventions can significantly reduce abandonment for digitally confident comparison shoppers.

---

### 2. Reproducible Evaluation

The combination of deterministic seeds, automated reporting, and automated testing enabled fully reproducible experiments.

This made it possible to compare strategies under controlled conditions.

---

### 3. Scope-Aware Funnel Logic

Out-of-scope paths such as Hospital, Premium, Opt. Plus, and Other Persons were correctly routed to advisor exits rather than artificially inflating conversion metrics.

---

# What Didn't Work

### 1. Persona-Awareness Was Not Universally Optimal

For Peter, the simple price_only strategy outperformed persona_aware.

This suggests that highly uncertain users may benefit more from simplicity than additional personalization.

---

### 2. Trust-Only Interventions Had Limited Impact

The trust_only strategy consistently improved conversion but never reached the performance of the persona-aware approach.

Trust alone appears insufficient for many users.

---

### 3. Health Questions Remained Challenging

While significant improvements were achieved around pricing stages, abandonment around the health-question stage improved only modestly.

This indicates that future work should focus more heavily on reducing friction during health-related interactions.

---

# What We'd Do with Another 36 Hours

### 1. Dynamic LLM-Generated Interventions

Replace static intervention templates with context-aware generated messaging.

---

### 2. Retrieval-Augmented Guidance

Connect the coach to UNIQA product documentation using RAG to provide grounded explanations.

---

### 3. Larger-Scale Simulation

Run significantly larger experiments and sensitivity analyses using Leonardo infrastructure.

---

### 4. A/B Testing Framework

Implement a framework for testing intervention variants against one another.

---

### 5. Additional Funnel Paths

Extend the simulation to:

* Hospital journeys
* Other Persons journeys
* Advisor-assisted journeys

---

# Track-Specific Deliverables

### Insurance AI (UNIQA)

* [x] Working Conversion Coach prototype runs
* [x] Simulation across at least three personas
* [x] Hypotheses document included in extras/hypotheses.md
* [x] Demo video shows persona-based behavior

---

# Credits & Dependencies

### Open-Source Libraries

* Python
* Streamlit
* Pytest

### Pre-Trained Models

None

### External APIs

None

### AI Coding Assistants Used

* ChatGPT
* Claude
* Codex
* Lovable

### Datasets

* UNIQA Hackathon briefing materials
* UNIQA persona descriptions
* UNIQA funnel drop-off information

---

# A Note on Honesty

The reported conversion improvements are simulation results and should not be interpreted as direct predictions of production performance.

The simulator is based on challenge-provided personas, funnel statistics, and behavioral assumptions.

Its primary purpose is to compare intervention strategies under controlled conditions and identify promising directions for future real-world experimentation.

---

Submitted by Team Knöpflemischung for Zero One Hack_01, 2026.
