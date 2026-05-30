from dataclasses import dataclass

from .coach import ConversionCoach
from .personas import Persona
from .simulator import JourneySimulator


REAL_INTERVENTIONS = {
    "price_reframing",
    "trust_and_value_reframe",
    "simple_recommendation",
    "transparency_reassurance",
    "trust_reassurance",
    "guided_reassurance",
    "generic_support",
}


@dataclass(frozen=True)
class InterventionMetrics:
    total_interventions: int

    annoying_interventions: int

    true_positives: int
    false_positives: int
    false_negatives: int
    true_negatives: int

    @property
    def annoyance_rate(self) -> float:
        if self.total_interventions == 0:
            return 0.0

        return (
            self.annoying_interventions
            / self.total_interventions
            * 100
        )

    @property
    def precision(self) -> float:
        denominator = (
            self.true_positives
            + self.false_positives
        )

        if denominator == 0:
            return 0.0

        return (
            self.true_positives
            / denominator
            * 100
        )

    @property
    def recall(self) -> float:
        denominator = (
            self.true_positives
            + self.false_negatives
        )

        if denominator == 0:
            return 0.0

        return (
            self.true_positives
            / denominator
            * 100
        )


def measure_annoyance_rate(
    persona: Persona,
    runs: int,
    seed: int,
) -> InterventionMetrics:
    total_interventions = 0
    annoying_interventions = 0

    true_positives = 0
    false_positives = 0
    false_negatives = 0
    true_negatives = 0

    for i in range(runs):
        run_seed = seed + i

        baseline_sim = JourneySimulator(
            seed=run_seed,
            coach=None,
        )

        coach_sim = JourneySimulator(
            seed=run_seed,
            coach=ConversionCoach(),
        )

        coach = ConversionCoach()

        baseline_converted, _ = baseline_sim.run(persona)

        intent = coach_sim._sample_intent(persona)

        intervention_triggered = False

        event4 = coach_sim._event_step4(
            persona,
            intent,
        )

        _, decision4 = coach.apply(
            persona,
            event4,
        )

        if (
            decision4.intervention_type
            in REAL_INTERVENTIONS
        ):
            intervention_triggered = True
            total_interventions += 1

        if not decision4.advisor_exit:
            event7 = coach_sim._event_step7(
                persona,
                intent,
            )

            _, decision7 = coach.apply(
                persona,
                event7,
            )

            if (
                decision7.intervention_type
                in REAL_INTERVENTIONS
            ):
                intervention_triggered = True
                total_interventions += 1

        needs_help = not baseline_converted

        if intervention_triggered and needs_help:
            true_positives += 1

        elif intervention_triggered and not needs_help:
            false_positives += 1
            annoying_interventions += 1

        elif not intervention_triggered and needs_help:
            false_negatives += 1

        else:
            true_negatives += 1

    return InterventionMetrics(
        total_interventions=total_interventions,
        annoying_interventions=annoying_interventions,
        true_positives=true_positives,
        false_positives=false_positives,
        false_negatives=false_negatives,
        true_negatives=true_negatives,
    )