# validation.md

# Validation & Limitations

## Purpose of This Document

This project was developed during a 36-hour hackathon.

The objective was to create a functioning prototype capable of evaluating intervention strategies in a controlled environment.

This document explains:

* Which components are grounded in challenge material
* Which components are simulated
* Which conclusions can reasonably be drawn
* Which conclusions should not be drawn

---

# What Is Based on Challenge Material

The following elements originate directly from the UNIQA challenge documentation.

## Funnel Structure

The simulation reproduces the major funnel stages described in the challenge material:

* Initial price stage
* Health-question stage
* Final price stage
* Advisor exits
* Conversion

---

## Personas

The project implements the three personas provided by the challenge:

* Franz
* Judith
* Peter

The simulation uses persona-specific characteristics derived from the provided briefing material.

---

## Scope Rules

The following paths are treated as out-of-scope exactly as specified:

* Hospital
* Other Persons
* Opt. Plus
* Premium

These users are routed to advisor exits and are never counted as online conversions.

---

## Funnel Drop-Off Behavior

The simulator was calibrated using the challenge information regarding major abandonment points, particularly around:

* Initial price display
* Final price display

---

# What Is Simulated

The following components are assumptions introduced by our team.

## Behavioral Signals

Examples:

* Long dwell time
* Price hovering
* Back navigation
* Repeated tariff changes

These signals are plausible indicators of hesitation but were not derived from production telemetry.

---

## Intervention Effects

The impact of interventions is simulated.

Examples:

* Price framing effects
* Trust messaging effects
* Persona-aware effects

The relative improvements observed in the project are therefore model outputs rather than measured production outcomes.

---

## Risk Scoring

The Detection Layer assigns risk scores based on heuristic logic.

The exact weighting is not based on historical UNIQA behavioral datasets.

---

# Why Simulation Was Necessary

The challenge does not provide:

* Real production user telemetry
* Historical clickstream data
* Intervention outcomes
* Live customer experiments

A simulation environment was therefore necessary to:

* Compare intervention strategies
* Evaluate hypotheses
* Measure relative performance differences

under controlled conditions.

---

# Interpretation of Results

## What We Can Say

The simulation suggests:

* Persona-aware interventions outperform generic interventions overall.
* Price-sensitive users benefit from price-oriented messaging.
* Different personas respond differently to interventions.
* Some users may prefer simplicity over personalization.

These findings are supported by repeated experiments within the simulation environment.

---

## What We Cannot Say

We cannot claim:

* A real-world conversion uplift of exactly 141.1%.
* That the measured improvements will transfer directly to production.
* That the simulator perfectly represents customer behavior.

Those claims would require real customer experiments and production validation.

---

# Reproducibility

All experiments are deterministic.

The project includes:

* Fixed seeds
* Automated reporting
* Automated testing

Current automated test status:

```text
8 passed
```

This ensures that results can be independently reproduced by reviewers and jurors.

---

# Known Limitations

## Limited Persona Coverage

Only three personas were modeled.

Real customer populations are substantially more diverse.

---

## No Production Telemetry

Behavioral signals are simulated rather than learned from real user activity.

---

## Rule-Based Interventions

The current Coach uses predefined logic.

Future versions could incorporate:

* LLM-generated messaging
* Reinforcement learning
* Retrieval-augmented recommendations

---

## No Real-Time Experimentation

The project does not include:

* A/B testing
* Online learning
* Production deployment

These would be natural next steps.

---

# Conclusion

The project should be viewed as a reproducible experimental framework for evaluating conversion-coaching strategies rather than a direct predictor of production performance.

Its primary contribution is demonstrating how behavioral signals and persona information can be combined to create adaptive interventions and generate measurable differences in funnel outcomes under controlled conditions.
