# Knöpflemischung — UNIQA AI-Guided Conversion Coach

Zero One Hack_01 — Insurance AI Track

Team:
Paul Feuerstein, Tizian Zimmermann

Repository:
https://github.com/gj96ktmqg9-cmd/Hack_Knoepfle_Mischung

---

# TL;DR for Judges

This project is a working prototype of an AI-guided Conversion Coach for UNIQA's online health insurance funnel.

It does **not** replace the insurance chatbot.

It answers a different question:

> When should the system intervene, and what intervention should it show?

The prototype combines:

* Behavioral risk detection
* Persona-aware decision logic
* Deterministic funnel simulation
* Intervention strategy comparison
* Automated reporting
* Test suite
* Streamlit dashboard

Headline simulation result:

| Metric                         | Value |
| ------------------------------ | ----: |
| Baseline conversion            | 5.74% |
| Persona-aware coach conversion | 13.84% |
| Relative uplift                | +141.1% |
| Precision                      | 93.5% |
| Recall                         | 87.1% |
| Annoyance rate                 | 4.1% |

Important:

These are **simulation results**, not production claims.

The system is a controlled evaluation framework for comparing intervention strategies.

---

# Executive Summary

Customers entering UNIQA's health insurance funnel show strong initial purchase intent but abandon the online journey at very high rates.

Known drop-off points include:

* Step 4: Initial price display
* Step 7: Final personalized price

Our solution is an AI-guided Conversion Coach that detects hesitation, abandonment signals, uncertainty, and comparison behavior in real time and responds with contextual interventions.

The goal is not to replace UNIQA's chatbot.

The goal is to determine:

* When intervention should happen
* Why a user is at risk
* Which intervention should be shown

The system combines:

* Persona simulation
* Behavioral signal detection
* Rule-based intervention logic
* Reproducible experimentation
* Automated evaluation
* Interactive dashboard visualization

---

# Problem Statement

UNIQA's online insurance calculator currently treats all users identically.

A highly price-sensitive comparison shopper receives the same experience as a trust-driven customer who primarily needs reassurance.

This creates unnecessary abandonment and missed conversion opportunities.

The challenge was to build a Conversion Coach capable of:

* Detecting abandonment risk
* Understanding persona intent
* Triggering appropriate interventions
* Measuring intervention impact through simulation

---

# What This Project Demonstrates

The UNIQA funnel currently treats all users the same.

Our hypothesis is:

> Different users abandon for different reasons and therefore require different interventions.

Examples:

* Franz is digital-first and comparison-oriented.
* Judith has strong purchase intent but requires reassurance.
* Peter is easily overwhelmed and benefits from guidance.

The coach detects behavioral signals such as:

* Long dwell time
* Price hover patterns
* Repeated tariff changes
* Back navigation
* Cancel-hover behavior
* Final price increase

The system then selects an intervention strategy:

* `price_only`
* `trust_only`
* `persona_aware`

---

# Scope Handling

The implementation follows the Insurance AI Track requirements.

## In Scope

* Private doctor tariffs
* Start
* Optimal
* Myself only
* Online-purchasable journey

## Out of Scope

* Hospital path
* Other persons
* Opt. Plus
* Premium

Out-of-scope users are routed to:

```text
advisor_exit