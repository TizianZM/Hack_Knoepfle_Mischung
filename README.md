# Hack_Knoepfle_Mischung
Hackathon_zero_one_hack
# UNIQA Coach – AI-Guided Conversion Flow

## Overview

This project is a prototype for an **AI-Guided Conversion Coach** for the UNIQA online health insurance journey.

The Coach detects behavioral risk signals during the online funnel and decides whether to intervene with a contextual message or route the user to an advisor when the selected path is outside the online-purchasable scope.

The project focuses on:

* real-time abandonment detection
* persona-based journey simulation
* contextual intervention logic
* before-vs-after comparison of conversion with and without the Coach

---

## Scope

The Coach only supports users who can complete the journey online.

### In scope

* Private-doctor tariffs
* Insurance for myself only
* Online-purchasable tariffs:

  * Start
  * Optimal

### Out of scope

* Hospital coverage
* Insurance for other persons
* Advisor-required tariffs:

  * Opt. Plus
  * Premium

Out-of-scope users are routed to an advisor and do not count as online conversions.

---

## Project Structure

```text
uniqa-coach/
├── src/
│   ├── coach.py
│   ├── detection_layer.py
│   ├── decision_layer.py
│   ├── events.py
│   ├── personas.py
│   └── simulator.py
│
├── experiments/
│   ├── run_baseline.py
│   ├── run_coach.py
│   ├── run_demo_output.py
│   └── run_personas.py
│
├── pixi.toml
└── README.md
```

---

## Core Components

### JourneySimulator

Location:

```text
src/simulator.py
```

The simulator runs synthetic customer journeys for different personas.

It currently focuses on the two highest-impact drop-off points:

* Step 4: Initial price display
* Step 7: Final price display

The simulator returns:

```python
(success: bool, stage: str)
```

Possible stages:

```text
step4_price
step7_final_price
advisor_exit
conversion
```

---

### ConversionCoach

Location:

```text
src/coach.py
```

The Coach orchestrates the Detection Layer and Decision Layer.

Workflow:

```text
Journey Event
      │
      ▼
Detection Layer
      │
      ▼
Decision Layer
      │
      ▼
Intervention or Advisor Exit
```

---

### Detection Layer

Location:

```text
src/detection_layer.py
```

The Detection Layer determines whether a user is at risk of abandoning the journey.

Supported signals:

* long dwell time
* price hover pattern
* back navigation
* repeated changes
* cancel hover
* final price increase
* complexity risk
* advisor-required tariff selection
* out-of-scope path selection

Output:

```python
Detection(
    risk_score=0.0-1.0,
    signals=[...]
)
```

---

### Decision Layer

Location:

```text
src/decision_layer.py
```

The Decision Layer determines which intervention should be shown.

Possible interventions:

```text
price_reframing
trust_and_value_reframe
simple_recommendation
transparency_reassurance
trust_reassurance
guided_reassurance
advisor_handoff
none
```

Interventions can reduce drop-off through configurable multipliers:

```python
expected_step4_multiplier=0.70
expected_step7_multiplier=0.62
```

Lower values indicate stronger expected conversion improvement.

---

### Personas

Location:

```text
src/personas.py
```

The simulation currently includes three personas:

| Persona | Segment        | Description                                   |
| ------- | -------------- | --------------------------------------------- |
| Franz   | Online Affine  | Digital, price-sensitive, comparison-oriented |
| Judith  | Rising Hybrids | Trust-driven, value-oriented                  |
| Peter   | Service Affine | Guidance-seeking, lower digital confidence    |

Each persona includes:

* traffic share
* baseline drop-off probabilities
* price sensitivity
* digital affinity
* service need
* trust need
* complexity tolerance
* preferred tariff

---

## Installation

### Using Pixi

Install dependencies:

```bash
pixi install
```

Run commands:

```bash
pixi run python experiments/run_baseline.py
```

### Using Python

Create a virtual environment and install dependencies manually.

Example:

```bash
python -m venv .venv
source .venv/bin/activate
```

---

## Running the Simulation

### Baseline

Run without the Coach:

```bash
python experiments/run_baseline.py
```

Example output:

```text
Franz BASELINE
step4_price: 45.2%
step7_final_price: 33.1%
conversion: 21.7%
```

---

### With Coach

Run with the Coach enabled:

```bash
python experiments/run_coach.py
```

Example output:

```text
Franz WITH COACH
step4_price: 31.8%
step7_final_price: 25.4%
conversion: 42.8%
```

---

### Persona Runs

```bash
python experiments/run_personas.py
```

Runs simulations for all personas and prints their outcomes.

---

### Demo Mode

```bash
python experiments/run_demo_output.py
```

Shows individual journey examples and intervention decisions.

Example:

```text
DEMO JOURNEY: Franz

[Step 4]
Long dwell time detected
Back navigation detected
Price hover pattern detected

Coach Intervention:
"Optimal costs €2.25/day — less than a coffee."

Result:
Continue Online
```

---

## Example Usage

```python
from src.coach import ConversionCoach
from src.events import JourneyEvent
from src.personas import FRANZ

coach = ConversionCoach()

event = JourneyEvent(
    step="step4_price",
    dwell_seconds=82,
    selected_tariff="Optimal",
    back_nav_count=1,
    hovers={"price": 4},
)

detection, decision = coach.apply(FRANZ, event)

print(detection)
print(decision)
```

---

## Measurement

The primary evaluation compares:

```text
Baseline Conversion
vs
Coach Conversion
```

Relevant metrics:

* conversion rate
* step 4 drop-off rate
* step 7 drop-off rate
* advisor exit rate

Advisor exits are valid handoffs but do not count as online conversions.

---

## Scope Boundary

The Coach only actively supports users who can complete the process online.

### Supported

```text
Doctor Visits
Myself Only
Start
Optimal
```

### Advisor Exit

```text
Hospital
Other Persons
Opt. Plus
Premium
```

These users are intentionally routed to an advisor.

---

## Current Limitations

This project is an MVP prototype.

Current limitations:

* Only the major drop-off points are modeled.
* The complete 15-step funnel is not simulated.
* Personas do not yet model explicit intent states.
* Intervention effectiveness is rule-based.
* No automatic reporting module exists yet.
* No cluster-scale execution yet.

---

## Recommended Next Steps

1. Weighted conversion reporting using persona traffic share.
2. Automatic before-vs-after report generation.
3. CSV export of simulation results.
4. Explicit intent modeling:

   * purchase
   * orientation
   * comparison
   * price check
5. Additional funnel-step simulation.
6. Side-by-side demo:

   * identical run without Coach
   * identical run with Coach
7. Automated tests.

---

## Definition of Done Coverage

Implemented:

* Conversion Coach
* Detection Layer
* Decision Layer
* Three synthetic personas
* Baseline simulation
* Coach simulation
* Demo journeys
* Advisor handoff logic
* Scope boundary enforcement

Partially implemented:

* Full-funnel simulation
* Conversion reporting
* Cluster-scale execution
* Advanced persona variants

---

## Summary

UNIQA Coach demonstrates how behavioral signals can be transformed into contextual interventions during an online insurance journey.

Instead of showing every user the same static process, the system reacts to hesitation, uncertainty, and abandonment signals.

Users who can complete online receive support. Users outside the supported scope are routed cleanly to an advisor.

The architecture is transparent, reproducible, and suitable as a foundation for future experimentation with machine learning, reinforcement learning, and large-scale simulation.
