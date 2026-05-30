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


STRATEGIES = [
    "price_only",
    "trust_only",
    "persona_aware",
]


STAGES = [
    "step4_price",
    "step6_health_questions",
    "step7_final_price",
    "advisor_exit",
    "conversion",
]


def make_coach(strategy):
    return lambda: ConversionCoach(strategy=strategy)


def run_simulation(persona, coach=None):
    sim = JourneySimulator(seed=SEED, coach=coach)
    results = Counter()

    for _ in range(N):
        _, stage = sim.run(persona)
        results[stage] += 1

    return results


def conversion_rate(results):
    return results["conversion"] / N * 100


def stage_rate(results, stage):
    return results[stage] / N * 100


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


def weighted_stage(results_by_persona_name, stage):
    total = 0.0

    for persona in PERSONAS:
        results = results_by_persona_name[persona.name]
        total += persona.traffic_share * stage_rate(results, stage)

    return total


def weighted_metric(metrics_by_persona_name, metric_name):
    total = 0.0

    for persona in PERSONAS:
        metrics = metrics_by_persona_name[persona.name]
        total += persona.traffic_share * getattr(metrics, metric_name)

    return total


def run_strategy(strategy):
    coach_results = {}
    intervention_results = {}

    for persona in PERSONAS:
        coach_results[persona.name] = run_simulation(
            persona,
            coach=ConversionCoach(strategy=strategy),
        )

        intervention_results[persona.name] = measure_annoyance_rate(
            persona=persona,
            runs=N,
            seed=SEED,
            coach_factory=make_coach(strategy),
        )

    return coach_results, intervention_results


def main():
    baseline_results = {}

    for persona in PERSONAS:
        baseline_results[persona.name] = run_simulation(
            persona,
            coach=None,
        )

    baseline_total = weighted_conversion(baseline_results)

    print("=" * 72)
    print("LEVEL 2 INTERVENTION VARIANT COMPARISON")
    print("=" * 72)
    print()
    print(f"Baseline conversion: {baseline_total:.2f}%")
    print()

    print(
        f"{'Strategy':<18}"
        f"{'Conversion':>12}"
        f"{'Uplift':>12}"
        f"{'Step 4 Exit':>14}"
        f"{'Step 6 Exit':>14}"
        f"{'Step 7 Exit':>14}"
        f"{'Annoyance':>12}"
        f"{'Precision':>12}"
        f"{'Recall':>12}"
    )
    print("-" * 122)

    strategy_cache = {}

    for strategy in STRATEGIES:
        coach_results, intervention_results = run_strategy(strategy)
        strategy_cache[strategy] = coach_results

        conversion = weighted_conversion(coach_results)
        uplift = uplift_percent(baseline_total, conversion)

        step4 = weighted_stage(coach_results, "step4_price")
        step6 = weighted_stage(coach_results, "step6_health_questions")
        step7 = weighted_stage(coach_results, "step7_final_price")

        annoyance = weighted_metric(intervention_results, "annoyance_rate")
        precision = weighted_metric(intervention_results, "precision")
        recall = weighted_metric(intervention_results, "recall")

        print(
            f"{strategy:<18}"
            f"{conversion:>11.2f}%"
            f"{uplift:>11.1f}%"
            f"{step4:>13.2f}%"
            f"{step6:>13.2f}%"
            f"{step7:>13.2f}%"
            f"{annoyance:>11.1f}%"
            f"{precision:>11.1f}%"
            f"{recall:>11.1f}%"
        )

    print()
    print("=" * 72)
    print("BASELINE DROP-OFF / EXIT DISTRIBUTION")
    print("=" * 72)

    for stage in STAGES:
        print(f"{stage:<24}{weighted_stage(baseline_results, stage):>8.2f}%")

    print()
    print("=" * 72)
    print("PER PERSONA CONVERSION AND STEP 6")
    print("=" * 72)

    for persona in PERSONAS:
        print()
        print(persona.name.upper())

        base_rate = conversion_rate(baseline_results[persona.name])
        base_step6 = stage_rate(
            baseline_results[persona.name],
            "step6_health_questions",
        )

        print(f"Baseline Conversion: {base_rate:.2f}%")
        print(f"Baseline Step 6 Exit: {base_step6:.2f}%")

        for strategy in STRATEGIES:
            coach_results = strategy_cache[strategy]

            rate = conversion_rate(coach_results[persona.name])
            uplift = uplift_percent(base_rate, rate)
            step6 = stage_rate(
                coach_results[persona.name],
                "step6_health_questions",
            )

            print(
                f"{strategy}: "
                f"Conversion {rate:.2f}% ({uplift:+.1f}%), "
                f"Step 6 Exit {step6:.2f}%"
            )


if __name__ == "__main__":
    main()