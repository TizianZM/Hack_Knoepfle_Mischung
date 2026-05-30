from dataclasses import dataclass
from .events import JourneyEvent
from .personas import Persona
from .decision_layer import Decision


@dataclass
class PersonaReaction:
    continues: bool
    reason: str
    trust_delta: float = 0.0
    confidence_delta: float = 0.0


class PersonaBot:
    def __init__(self, persona: Persona, rng):
        self.persona = persona
        self.rng = rng
        self.trust = persona.trust_need
        self.confidence = persona.digital_affinity
        self.price_stress = persona.price_sensitivity

    def create_step4_event(self, intent: str) -> JourneyEvent:
        dwell = self.rng.randint(40, 160)

        if self.persona.name == "Peter":
            dwell += 30

        if intent in {"comparison", "price_check"}:
            dwell += 25

        return JourneyEvent(
            step="step4_price",
            dwell_seconds=dwell,
            hovers={"price": self.rng.randint(1, 6)},
            back_nav_count=1 if intent in {"comparison", "price_check"} else 0,
            repeated_changes=self.rng.randint(0, 3),
            selected_tariff=self.persona.preferred_tariff,
        )

    def create_step7_event(self, intent: str) -> JourneyEvent:
        initial = 68.14 if self.persona.preferred_tariff == "Optimal" else 38.74
        multiplier = self.rng.choice([1.00, 1.05, 1.12, 1.25, 1.40])

        return JourneyEvent(
            step="step7_final_price",
            dwell_seconds=self.rng.randint(60, 190),
            hovers={
                "price": self.rng.randint(2, 6),
                "cancel": self.rng.randint(0, 3),
            },
            selected_tariff=self.persona.preferred_tariff,
            initial_price=initial,
            final_price=round(initial * multiplier, 2),
        )

    def react_to_decision(self, decision: Decision) -> PersonaReaction:
        if decision.advisor_exit:
            return PersonaReaction(
                continues=False,
                reason="Advisor handoff required",
            )

        if decision.intervention_type == "none":
            return PersonaReaction(
                continues=True,
                reason="No intervention shown",
            )

        score = 0.5

        if self.persona.name == "Franz":
            if "price" in decision.intervention_type or "transparency" in decision.intervention_type:
                score += 0.25

        if self.persona.name == "Judith":
            if "trust" in decision.intervention_type or "reassurance" in decision.intervention_type:
                score += 0.30

        if self.persona.name == "Peter":
            if "simple" in decision.intervention_type or "guided" in decision.intervention_type:
                score += 0.30

        score += self.persona.digital_affinity * 0.10
        score -= self.persona.service_need * 0.10

        continues = self.rng.random() < min(max(score, 0.05), 0.95)

        return PersonaReaction(
            continues=continues,
            reason=f"Reacted to {decision.intervention_type}",
        )
    