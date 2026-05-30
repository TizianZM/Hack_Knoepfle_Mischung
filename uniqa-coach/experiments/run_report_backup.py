import sys
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.coach import ConversionCoach
from src.metrics import measure_annoyance_rate
from src.personas import PERSONAS
from src.simulator import JourneySimulator


N = 10_000
SEED = 42


def run_simulation(persona, use_coach=False):
    coach = ConversionCoach() if use_coach else None
    sim = JourneySimulator(seed=SEED, coach=coach)

    results = Counter()

    for _ in range(N):
        _, stage = sim.run(persona)
        results[stage] += 1

    return results


def conversion_rate(results):
    return results["conversion"] / N * 100


def uplift_percent(baseline_rate, coach_rate):
    if baseline_rate == 0:
        return 0.0

    return ((coach_rate - baseline_rate) / baseline_rate) * 100


def weighted_conversion(results_by_persona_name):
    total = 0.0

    for persona in PERSONAS:
        results = results_by_persona_name[persona.name]
        total += persona.traffic_share * conversion_rate(results)

    return total


def weighted_annoyance(annoyance_by_persona_name):
    total = 0.0

    for persona in PERSONAS:
        metrics = annoyance_by_persona_name[persona.name]
        total += persona.traffic_share * metrics.annoyance_rate

    return total


def weighted_precision(annoyance_by_persona_name):
    total = 0.0

    for persona in PERSONAS:
        metrics = annoyance_by_persona_name[persona.name]
        total += persona.traffic_share * metrics.precision

    return total


def weighted_recall(annoyance_by_persona_name):
    total = 0.0

    for persona in PERSONAS:
        metrics = annoyance_by_persona_name[persona.name]
        total += persona.traffic_share * metrics.recall

    return total


def main():
    baseline_results = {}
    coach_results = {}
    intervention_results = {}

    for persona in PERSONAS:
        baseline_results[persona.name] = run_simulation(persona, use_coach=False)
        coach_results[persona.name] = run_simulation(persona, use_coach=True)
        intervention_results[persona.name] = measure_annoyance_rate(
            persona=persona,
            runs=N,
            seed=SEED,
        )

    baseline_total = weighted_conversion(baseline_results)
    coach_total = weighted_conversion(coach_results)
    total_uplift = uplift_percent(baseline_total, coach_total)

    total_annoyance = weighted_annoyance(intervention_results)
    total_precision = weighted_precision(intervention_results)
    total_recall = weighted_recall(intervention_results)

    print("=" * 48)
    print("OVERALL RESULTS")
    print("=" * 48)
    print()
    print("BASELINE")
    print(f"Conversion: {baseline_total:.1f}%")
    print()
    print("WITH COACH")
    print(f"Conversion: {coach_total:.1f}%")
    print()
    print("UPLIFT")
    print(f"+{total_uplift:.1f}%")
    print()
    print("INTERVENTION QUALITY")
    print(f"Weighted Annoyance Rate: {total_annoyance:.1f}%")
    print(f"Weighted Precision: {total_precision:.1f}%")
    print(f"Weighted Recall: {total_recall:.1f}%")
    print()
    print("-" * 32)
    print()

    for persona in PERSONAS:
        baseline_rate = conversion_rate(baseline_results[persona.name])
        coach_rate = conversion_rate(coach_results[persona.name])
        persona_uplift = uplift_percent(baseline_rate, coach_rate)
        metrics = intervention_results[persona.name]

        print(persona.name.upper())
        print(f"Baseline: {baseline_rate:.1f}%")
        print(f"Coach: {coach_rate:.1f}%")
        print(f"Uplift: +{persona_uplift:.1f}%")
        print(f"Interventions: {metrics.total_interventions}")
        print(f"Annoying interventions: {metrics.annoying_interventions}")
        print(f"Annoyance Rate: {metrics.annoyance_rate:.1f}%")
        print(f"Precision: {metrics.precision:.1f}%")
        print(f"Recall: {metrics.recall:.1f}%")
        print(f"TP: {metrics.true_positives}")
        print(f"FP: {metrics.false_positives}")
        print(f"FN: {metrics.false_negatives}")
        print(f"TN: {metrics.true_negatives}")
        print()


if __name__ == "__main__":
    main()