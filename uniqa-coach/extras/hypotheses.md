# Hypotheses Validation

This document summarizes the key hypotheses tested during the development of the UNIQA Conversion Coach and whether they were supported by our simulation results.

---

# Hypothesis 1

## Statement

Users with strong price sensitivity respond better to price-focused interventions than to generic trust-focused interventions.

---

## Why We Believed This

The UNIQA persona material identifies users such as Franz as highly digital, comparison-driven customers.

Their primary decision driver is value-for-money rather than advisor trust.

We therefore expected price framing to outperform trust-based messaging for this segment.

---

## Experiment

Compared:

* price_only
* trust_only

Measured:

* Conversion rate
* Relative uplift
* Persona-specific performance

---

## Result

Overall:

| Strategy   | Conversion |
| ---------- | ---------- |
| price_only | 12.98%     |
| trust_only | 12.83%     |

Franz:

| Strategy   | Conversion |
| ---------- | ---------- |
| price_only | 10.76%     |
| trust_only | 10.55%     |

---

## Conclusion

✅ Validated

Price-based interventions consistently outperformed trust-only interventions.

The difference was not enormous, but it was stable across experiments and aligned with the behavioral assumptions for comparison-oriented users.

---

# Hypothesis 2

## Statement

Persona-aware interventions outperform generic intervention strategies.

---

## Why We Believed This

Different customer types abandon the funnel for different reasons.

A trust-driven customer should not receive the same intervention as a price-sensitive comparison shopper.

We therefore expected personalized interventions to outperform one-size-fits-all approaches.

---

## Experiment

Compared:

* price_only
* trust_only
* persona_aware

Measured:

* Overall conversion
* Persona-specific conversion
* Relative uplift

---

## Result

| Strategy      | Conversion |
| ------------- | ---------- |
| price_only    | 12.98%     |
| trust_only    | 12.83%     |
| persona_aware | 13.84%     |

Relative uplift:

| Strategy      | Uplift  |
| ------------- | ------- |
| price_only    | +126.1% |
| trust_only    | +123.4% |
| persona_aware | +141.1% |

---

## Conclusion

✅ Validated

The persona-aware strategy achieved the highest conversion rate and highest relative uplift.

This supports the core idea that behavioral context and persona information should both influence intervention decisions.

---

# Hypothesis 3

## Statement

Not all personas benefit equally from personalization.

---

## Why We Believed This

Highly uncertain users may prefer simple guidance rather than additional personalization.

We expected some personas to react differently to increasingly sophisticated interventions.

---

## Experiment

Compared persona-aware against price_only for all personas.

---

## Result

### Franz

| Strategy      | Conversion |
| ------------- | ---------- |
| price_only    | 10.76%     |
| persona_aware | 13.40%     |

---

### Judith

| Strategy      | Conversion |
| ------------- | ---------- |
| price_only    | 16.06%     |
| persona_aware | 17.24%     |

---

### Peter

| Strategy      | Conversion |
| ------------- | ---------- |
| price_only    | 13.91%     |
| persona_aware | 9.86%      |

---

## Conclusion

✅ Validated

Franz and Judith benefited from persona-aware interventions.

Peter did not.

For Peter, the simpler price-focused intervention achieved better results.

This suggests that highly uncertain users may become overwhelmed by more complex intervention logic and may instead benefit from straightforward guidance.

This was one of the most interesting findings of the project.

---

# Overall Findings

The experiments support three main conclusions:

1. Price sensitivity is an important conversion driver.
2. Persona-aware interventions outperform generic interventions overall.
3. Different personas require different intervention strategies, and more personalization is not always better.

These findings support the development of adaptive conversion coaching systems rather than static, one-size-fits-all funnel experiences.
