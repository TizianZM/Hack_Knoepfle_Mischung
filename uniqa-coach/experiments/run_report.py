import json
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
STRATEGIES = ["price_only", "trust_only", "persona_aware"]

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
    return sum(
        persona.traffic_share * conversion_rate(results_by_persona_name[persona.name])
        for persona in PERSONAS
    )


def weighted_stage_rate(results_by_persona_name, stage):
    return sum(
        persona.traffic_share * stage_rate(results_by_persona_name[persona.name], stage)
        for persona in PERSONAS
    )


def weighted_metric(metrics_by_persona_name, metric_name):
    return sum(
        persona.traffic_share * getattr(metrics_by_persona_name[persona.name], metric_name)
        for persona in PERSONAS
    )


def serialize_stage_rates(results):
    return {stage: stage_rate(results, stage) for stage in STAGES}


def main():
    baseline_results = {
        persona.name: run_simulation(persona, coach=None)
        for persona in PERSONAS
    }

    baseline_total = weighted_conversion(baseline_results)
    strategy_outputs = {}

    for strategy in STRATEGIES:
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

        conversion = weighted_conversion(coach_results)

        strategy_outputs[strategy] = {
            "conversion": conversion,
            "uplift": uplift_percent(baseline_total, conversion),
            "annoyance": weighted_metric(intervention_results, "annoyance_rate"),
            "precision": weighted_metric(intervention_results, "precision"),
            "recall": weighted_metric(intervention_results, "recall"),
            "dropoffs": {
                stage: weighted_stage_rate(coach_results, stage)
                for stage in STAGES
            },
            "personas": {},
        }

        for persona in PERSONAS:
            base_results = baseline_results[persona.name]
            coach_persona_results = coach_results[persona.name]

            base_rate = conversion_rate(base_results)
            coach_rate = conversion_rate(coach_persona_results)

            strategy_outputs[strategy]["personas"][persona.name] = {
                "baseline": base_rate,
                "coach": coach_rate,
                "uplift": uplift_percent(base_rate, coach_rate),
                "baseline_stages": serialize_stage_rates(base_results),
                "coach_stages": serialize_stage_rates(coach_persona_results),
            }

    best = strategy_outputs["persona_aware"]

    output = {
        "n": N,
        "seed": SEED,
        "stages": STAGES,
        "scope_note": (
            "step5_addons belongs to the hospital/Sonderklasse path and is outside "
            "the online-purchasable coaching scope. The in-scope mid-funnel friction "
            "is represented as step6_health_questions."
        ),
        "overall": {
            "baseline_conversion": baseline_total,
            "coach_conversion": best["conversion"],
            "uplift": best["uplift"],
            "annoyance": best["annoyance"],
            "precision": best["precision"],
            "recall": best["recall"],
            "baseline_dropoffs": {
                stage: weighted_stage_rate(baseline_results, stage)
                for stage in STAGES
            },
            "coach_dropoffs": best["dropoffs"],
        },
        "personas": best["personas"],
        "strategies": strategy_outputs,
    }

    output_dir = PROJECT_ROOT / "outputs"
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "results.json"

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print("=" * 48)
    print("OVERALL RESULTS")
    print("=" * 48)
    print()
    print(f"BASELINE Conversion: {baseline_total:.2f}%")
    print(f"WITH COACH Conversion: {best['conversion']:.2f}%")
    print(f"UPLIFT: +{best['uplift']:.1f}%")
    print()
    print("INTERVENTION QUALITY")
    print(f"Weighted Annoyance Rate: {best['annoyance']:.1f}%")
    print(f"Weighted Precision: {best['precision']:.1f}%")
    print(f"Weighted Recall: {best['recall']:.1f}%")
    print()
    print("DROP-OFFS / OUTCOMES")
    for stage in STAGES:
        base = output["overall"]["baseline_dropoffs"][stage]
        coach = output["overall"]["coach_dropoffs"][stage]
        print(f"{stage}: baseline {base:.2f}% | coach {coach:.2f}%")
    print()
    print(f"Saved results to: {output_path}")


if __name__ == "__main__":
    main()