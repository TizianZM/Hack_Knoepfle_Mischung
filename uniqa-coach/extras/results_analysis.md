# results_analysis.md

# Results Analysis

## Overview

The objective of this project was not merely to increase conversion rates, but to understand how different customer personas respond to different intervention strategies.

To achieve this, we evaluated three intervention approaches:

* price_only
* trust_only
* persona_aware

against a baseline funnel without coaching.

All experiments were executed using deterministic seeds to ensure reproducibility.

---

# Overall Performance

| Metric          | Baseline | Persona-Aware |
| --------------- | -------- | ------------- |
| Conversion Rate | 5.74%    | 13.84%        |
| Relative Uplift | -        | +141.1%       |
| Precision       | -        | 93.5%         |
| Recall          | -        | 87.1%         |
| Annoyance Rate  | -        | 4.1%          |

The persona-aware strategy achieved the strongest overall performance.

This indicates that combining behavioral signals with persona information creates more effective interventions than using a single generic strategy.

---

# Funnel Analysis

## Step 4 — Initial Price Display

This was the largest abandonment point in the baseline funnel.

| Stage       | Baseline | Persona-Aware |
| ----------- | -------- | ------------- |
| Step 4 Exit | 68.82%   | 49.41%        |

This represents the largest absolute improvement observed in the project.

The result suggests that uncertainty immediately after seeing the first price is a major driver of abandonment.

Interventions delivered at this moment appear highly effective.

---

## Step 6 — Health Questions

| Stage       | Baseline | Persona-Aware |
| ----------- | -------- | ------------- |
| Step 6 Exit | 7.14%    | 9.26%         |

Unlike the pricing stages, health-question abandonment was not significantly reduced.

In fact, it increased slightly.

Possible explanations:

* Users who would previously abandon at Step 4 now continue further.
* Some of these users ultimately leave during the health-question stage.
* Health-related concerns may require different intervention strategies than pricing concerns.

This indicates a potential area for future improvement.

---

## Step 7 — Final Price

| Stage       | Baseline | Persona-Aware |
| ----------- | -------- | ------------- |
| Step 7 Exit | 18.30%   | 16.86%        |

A modest improvement was observed.

While interventions helped reduce final-price abandonment, the impact was smaller than at Step 4.

This suggests that early-stage intervention is more valuable than attempting to recover users at the final decision point.

---

# Persona Analysis

## Franz

### Result

| Metric          | Value   |
| --------------- | ------- |
| Baseline        | 4.85%   |
| Persona-Aware   | 13.40%  |
| Relative Uplift | +176.3% |

### Interpretation

Franz represents a highly digital and comparison-oriented customer.

The strong uplift suggests that contextual interventions are particularly effective when users actively evaluate value and alternatives.

Franz appears highly responsive to:

* Price framing
* Value explanations
* Decision support

This persona benefited most from adaptive intervention logic.

---

## Judith

### Result

| Metric          | Value   |
| --------------- | ------- |
| Baseline        | 8.21%   |
| Persona-Aware   | 17.24%  |
| Relative Uplift | +110.0% |

### Interpretation

Judith already enters the funnel with relatively strong purchase intent.

The Coach primarily reduced uncertainty rather than generating entirely new demand.

Trust-building interventions appeared particularly valuable.

Because Judith already converts more frequently than the other personas, there is naturally less room for improvement.

---

## Peter

### Result

| Strategy      | Conversion |
| ------------- | ---------- |
| price_only    | 13.91%     |
| persona_aware | 9.86%      |

### Interpretation

Peter produced the most surprising result.

Unlike Franz and Judith, Peter performed better with a simpler intervention strategy.

Possible explanation:

* Peter is more easily overwhelmed.
* Additional personalization may increase cognitive load.
* Simple guidance may be more effective than sophisticated intervention logic.

This demonstrates an important product insight:

More personalization is not always better.

---

# Strategy Analysis

## Price-Only

Strengths:

* Simple
* Consistent
* Effective for price-sensitive users

Weaknesses:

* Ignores persona differences
* Limited adaptability

---

## Trust-Only

Strengths:

* Reassurance
* Transparency
* Low annoyance

Weaknesses:

* Lower conversion performance
* Insufficient for strongly price-sensitive users

---

## Persona-Aware

Strengths:

* Highest overall conversion
* Best uplift
* Most adaptive

Weaknesses:

* More complexity
* Not optimal for every persona

---

# Key Learnings

1. The largest opportunity exists immediately after the first price display.
2. Different personas require different intervention strategies.
3. Price sensitivity remains a dominant conversion driver.
4. Simplicity can outperform personalization for highly uncertain users.
5. Behavioral context should influence intervention decisions.

These findings support the use of adaptive conversion coaching rather than static funnel experiences.
