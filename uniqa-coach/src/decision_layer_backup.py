from dataclasses import dataclass

from .detection_layer import Detection
from .events import JourneyEvent
from .personas import Persona


@dataclass(frozen=True)
class Decision:
    intervention_type: str
    message: str
    expected_step4_multiplier: float = 1.0
    expected_step7_multiplier: float = 1.0
    advisor_exit: bool = False


class DecisionLayer:
    def decide(self, persona: Persona, event: JourneyEvent, detection: Detection) -> Decision:
        if detection.out_of_scope:
            return Decision(
                intervention_type="advisor_handoff",
                message=(
                    f"{detection.reason}. We route this path cleanly to an advisor; "
                    "it does not count as online conversion in this track."
                ),
                advisor_exit=True,
            )

        if detection.risk_score < 0.45:
            return Decision(
                intervention_type="none",
                message="No intervention needed: risk below threshold.",
            )

        if event.step == "step4_price":
            if persona.name == "Franz":
                return Decision(
                    intervention_type="price_reframing",
                    message=(
                        "Optimal costs €2.25/day — less than a coffee. "
                        "Covers therapies, medications, and medical aids."
                    ),
                    expected_step4_multiplier=0.70,
                )

            if persona.name == "Judith":
                return Decision(
                    intervention_type="trust_and_value_reframe",
                    message=(
                        "Optimal gives broader coverage than Start and can still be "
                        "completed online. You can compare calmly before continuing."
                    ),
                    expected_step4_multiplier=0.72,
                )

            if persona.name == "Peter":
                return Decision(
                    intervention_type="simple_recommendation",
                    message=(
                        "Recommended: Optimal. It is the safer online choice because "
                        "it includes therapies, medication coverage, and medical aids."
                    ),
                    expected_step4_multiplier=0.78,
                )

        if event.step == "step7_final_price":
            price_gap = 0.0

            if event.initial_price is not None and event.final_price is not None:
                price_gap = event.final_price - event.initial_price

            if persona.name == "Franz":
                return Decision(
                    intervention_type="transparency_reassurance",
                    message=(
                        f"Your final price accounts for your personal health profile. "
                        f"It's €{price_gap:.2f} more than estimated. "
                        "You can still complete online right now."
                    ),
                    expected_step7_multiplier=0.62,
                )

            if persona.name == "Judith":
                return Decision(
                    intervention_type="trust_reassurance",
                    message=(
                        "The final price reflects your personal answers. "
                        "You can review everything once more before completing the online purchase."
                    ),
                    expected_step7_multiplier=0.68,
                )

            if persona.name == "Peter":
                return Decision(
                    intervention_type="guided_reassurance",
                    message=(
                        "You are almost finished. The price is now final, "
                        "and you can complete the purchase online without another appointment."
                    ),
                    expected_step7_multiplier=0.85,
                )

        return Decision(
            intervention_type="generic_support",
            message="Short explanation and next best step.",
            expected_step4_multiplier=0.90,
            expected_step7_multiplier=0.90,
        )