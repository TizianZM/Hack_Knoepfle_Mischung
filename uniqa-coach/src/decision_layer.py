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
    def __init__(self, strategy: str = "persona_aware") -> None:
        self.strategy = strategy

    def decide(
        self,
        persona: Persona,
        event: JourneyEvent,
        detection: Detection,
    ) -> Decision:
        if detection.out_of_scope:
            return Decision(
                intervention_type="advisor_handoff",
                message=(
                    f"{detection.reason}. We route this path cleanly to an advisor; "
                    "it does not count as online conversion in this track."
                ),
                advisor_exit=True,
            )

        if event.step == "step5_addons":
            return Decision(
                intervention_type="advisor_handoff",
                message=(
                    "The add-on coverage step belongs to the hospital/Sonderklasse path, "
                    "which is outside the online-purchasable coaching scope. "
                    "We route this path cleanly to an advisor."
                ),
                advisor_exit=True,
            )

        if detection.risk_score < 0.45:
            return Decision(
                intervention_type="none",
                message="No intervention needed: risk below threshold.",
            )

        if self.strategy == "price_only":
            return self._price_only(event)

        if self.strategy == "trust_only":
            return self._trust_only(event)

        return self._persona_aware(persona, event)

    def _price_only(self, event: JourneyEvent) -> Decision:
        if event.step == "step4_price":
            return Decision(
                intervention_type="price_only",
                message=(
                    "Optimal costs €2.25 per day — less than many everyday purchases. "
                    "It includes therapies, medication coverage, and medical aids."
                ),
                expected_step4_multiplier=0.74,
            )

        if event.step == "step7_final_price":
            price_gap = self._price_gap(event)

            return Decision(
                intervention_type="price_only",
                message=(
                    f"The final price is €{price_gap:.2f} above the first estimate. "
                    "You can still complete the purchase fully online today."
                ),
                expected_step7_multiplier=0.72,
            )

        return Decision(
            intervention_type="price_only",
            message="The online tariff remains a strong value option.",
            expected_step4_multiplier=0.90,
            expected_step7_multiplier=0.90,
        )

    def _trust_only(self, event: JourneyEvent) -> Decision:
        if event.step == "step4_price":
            return Decision(
                intervention_type="trust_only",
                message=(
                    "You can compare the tariffs calmly before continuing. "
                    "All important product details remain visible during the process."
                ),
                expected_step4_multiplier=0.78,
            )

        if event.step == "step7_final_price":
            return Decision(
                intervention_type="trust_only",
                message=(
                    "The final price reflects your personal answers. "
                    "You can review everything once more before completing the purchase."
                ),
                expected_step7_multiplier=0.70,
            )

        return Decision(
            intervention_type="trust_only",
            message="You can review the details before making a final decision.",
            expected_step4_multiplier=0.90,
            expected_step7_multiplier=0.90,
        )

    def _persona_aware(self, persona: Persona, event: JourneyEvent) -> Decision:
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
                        "Recommended: Start or Optimal. These are the online-purchasable options. "
                        "You can continue step by step without booking an appointment."
                    ),
                    expected_step4_multiplier=0.78,
                )

        if event.step == "step7_final_price":
            price_gap = self._price_gap(event)

            if persona.name == "Franz":
                return Decision(
                    intervention_type="transparency_reassurance",
                    message=(
                        "Your final price accounts for your personal health profile. "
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

    def _price_gap(self, event: JourneyEvent) -> float:
        if event.initial_price is None or event.final_price is None:
            return 0.0

        return event.final_price - event.initial_price