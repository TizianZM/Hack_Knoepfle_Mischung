
import random
from typing import Optional, Tuple
from .coach import ConversionCoach
from .events import JourneyEvent
from .personas import Persona, FRANZ

class JourneySimulator:
    def __init__(self, seed: Optional[int] = None, coach: Optional[ConversionCoach] = None):
        self.random = random.Random(seed)
        self.coach = coach

    def _event_step4(self, persona: Persona) -> JourneyEvent:
        dwell = int(self.random.triangular(30, 140, 65 if persona.name != "Peter" else 110))
        tariff = persona.preferred_tariff
        clicks = []
        back = 0
        # Franz often tests advisor-only tariffs while comparing.
        if persona.name == "Franz" and self.random.random() < 0.35:
            tariff = "Premium"
            clicks.append("Premium")
            back = 1
        return JourneyEvent(
            step="step4_price",
            dwell_seconds=dwell,
            hovers={"price": self.random.randint(1, 5)},
            clicks=clicks,
            back_nav_count=back,
            repeated_changes=self.random.randint(0, 3),
            selected_tariff=tariff,
        )

    def _event_step7(self, persona: Persona) -> JourneyEvent:
        initial = 68.14 if persona.preferred_tariff == "Optimal" else 38.74
        increase = self.random.choice([1.00, 1.05, 1.12, 1.25, 1.40])
        return JourneyEvent(
            step="step7_final_price",
            dwell_seconds=int(self.random.triangular(40, 180, 95)),
            hovers={"price": self.random.randint(2, 6), "cancel": self.random.randint(0, 2)},
            selected_tariff=persona.preferred_tariff,
            initial_price=initial,
            final_price=round(initial * increase, 2),
        )

    def run(self, persona: Persona = FRANZ) -> Tuple[bool, str]:
        event4 = self._event_step4(persona)
        step4_dropoff = persona.step4_dropoff
        step7_dropoff = persona.step7_dropoff

        if self.coach:
            detection, decision = self.coach.apply(persona, event4)
            if decision.advisor_exit:
                return False, "advisor_exit"
            step4_dropoff *= decision.expected_step4_multiplier

        if self.random.random() < step4_dropoff:
            return False, "step4_price"

        event7 = self._event_step7(persona)
        if self.coach:
            detection, decision = self.coach.apply(persona, event7)
            if decision.advisor_exit:
                return False, "advisor_exit"
            step7_dropoff *= decision.expected_step7_multiplier

        if self.random.random() < step7_dropoff:
            return False, "step7_final_price"

        return True, "conversion"
