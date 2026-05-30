import random
from typing import Optional, Tuple

from .coach import ConversionCoach
from .events import JourneyEvent
from .personas import FRANZ, Persona


# Real UNIQA funnel baseline for the online-purchasable path:
# Step 4: initial price / tariff selection
# Step 6: health questions / personal data friction
# Step 7: final price after health assessment
#
# Important:
# The original Step 5 "add-ons" belongs to the hospital/Sonderklasse path
# and is outside the coaching scope. Therefore it is NOT simulated as
# "step5_addons" in the in-scope online journey.
BASE_STEP4_DROPOFF = 0.66
BASE_HEALTH_QUESTIONS_DROPOFF = 0.24
BASE_STEP7_DROPOFF = 0.78


class JourneySimulator:
    def __init__(
        self,
        seed: Optional[int] = None,
        coach: Optional[ConversionCoach] = None,
    ):
        self.random = random.Random(seed)
        self.coach = coach

    def _sample_intent(self, persona: Persona) -> str:
        intents = list(persona.intent_distribution.keys())
        weights = list(persona.intent_distribution.values())
        return self.random.choices(intents, weights=weights, k=1)[0]

    def _intent_dropoff_multiplier(self, intent: str, step: str) -> float:
        if intent == "purchase":
            return 0.80

        if intent == "orientation":
            if step == "step4_price":
                return 1.10
            if step == "step6_health_questions":
                return 1.15
            if step == "step7_final_price":
                return 1.20

        if intent == "comparison":
            if step == "step4_price":
                return 1.15
            if step == "step6_health_questions":
                return 1.05
            if step == "step7_final_price":
                return 1.10

        if intent == "price_check":
            if step == "step4_price":
                return 1.35
            if step == "step6_health_questions":
                return 1.10
            if step == "step7_final_price":
                return 1.50

        return 1.00

    def _event_step4(self, persona: Persona, intent: str) -> JourneyEvent:
        dwell_mode = 65

        if persona.name == "Peter":
            dwell_mode = 110

        if intent == "comparison":
            dwell_mode += 20

        if intent == "price_check":
            dwell_mode += 30

        dwell = int(self.random.triangular(30, 160, dwell_mode))

        tariff = persona.preferred_tariff
        clicks = []
        back = 0
        repeated_changes = self.random.randint(0, 3)

        if intent == "comparison":
            repeated_changes += 1
            back = self.random.choice([0, 1, 1])

        if intent == "price_check":
            back = self.random.choice([0, 1])
            repeated_changes += self.random.choice([0, 1])

        # Franz sometimes tests the advisory-only Premium tariff.
        # This is valid simulation behavior, but the Coach must route it
        # cleanly to advisor instead of treating it as online conversion.
        if (
            persona.name == "Franz"
            and intent == "comparison"
            and self.random.random() < 0.35
        ):
            tariff = "Premium"
            clicks.append("Premium")
            back = 1

        return JourneyEvent(
            step="step4_price",
            dwell_seconds=dwell,
            hovers={"price": self.random.randint(1, 6)},
            clicks=clicks,
            back_nav_count=back,
            repeated_changes=repeated_changes,
            selected_tariff=tariff,
        )

    def _event_step7(self, persona: Persona, intent: str) -> JourneyEvent:
        initial = 68.14 if persona.preferred_tariff == "Optimal" else 38.74

        if intent == "purchase":
            increase_options = [1.00, 1.05, 1.12]
        elif intent == "orientation":
            increase_options = [1.00, 1.05, 1.12, 1.25]
        elif intent == "comparison":
            increase_options = [1.05, 1.12, 1.25, 1.40]
        elif intent == "price_check":
            increase_options = [1.12, 1.25, 1.40]
        else:
            increase_options = [1.00, 1.05, 1.12, 1.25, 1.40]

        increase = self.random.choice(increase_options)

        dwell_mode = 95

        if intent == "comparison":
            dwell_mode += 20

        if intent == "price_check":
            dwell_mode += 35

        cancel_hover_max = 2

        if intent in {"comparison", "price_check"}:
            cancel_hover_max = 3

        return JourneyEvent(
            step="step7_final_price",
            dwell_seconds=int(self.random.triangular(40, 190, dwell_mode)),
            hovers={
                "price": self.random.randint(2, 6),
                "cancel": self.random.randint(0, cancel_hover_max),
            },
            selected_tariff=persona.preferred_tariff,
            initial_price=initial,
            final_price=round(initial * increase, 2),
        )

    def run(self, persona: Persona = FRANZ) -> Tuple[bool, str]:
        intent = self._sample_intent(persona)

        event4 = self._event_step4(persona, intent)

        step4_dropoff = BASE_STEP4_DROPOFF
        health_questions_dropoff = BASE_HEALTH_QUESTIONS_DROPOFF
        step7_dropoff = BASE_STEP7_DROPOFF

        step4_dropoff *= self._intent_dropoff_multiplier(
            intent,
            "step4_price",
        )
        health_questions_dropoff *= self._intent_dropoff_multiplier(
            intent,
            "step6_health_questions",
        )
        step7_dropoff *= self._intent_dropoff_multiplier(
            intent,
            "step7_final_price",
        )

        step4_dropoff = min(step4_dropoff, 1.0)
        health_questions_dropoff = min(health_questions_dropoff, 1.0)
        step7_dropoff = min(step7_dropoff, 1.0)

        if self.coach:
            _, decision = self.coach.apply(persona, event4)

            if decision.advisor_exit:
                return False, "advisor_exit"

            step4_dropoff *= decision.expected_step4_multiplier
            step4_dropoff = min(step4_dropoff, 1.0)

        if self.random.random() < step4_dropoff:
            return False, "step4_price"

        # This represents unavoidable mid-funnel friction on the in-scope
        # online path, e.g. health questions / personal data effort.
        # It is intentionally NOT named step5_addons, because Step 5 add-ons
        # belong to the out-of-scope hospital path.
        if self.random.random() < health_questions_dropoff:
            return False, "step6_health_questions"

        event7 = self._event_step7(persona, intent)

        if self.coach:
            _, decision = self.coach.apply(persona, event7)

            if decision.advisor_exit:
                return False, "advisor_exit"

            step7_dropoff *= decision.expected_step7_multiplier
            step7_dropoff = min(step7_dropoff, 1.0)

        if self.random.random() < step7_dropoff:
            return False, "step7_final_price"

        return True, "conversion" 