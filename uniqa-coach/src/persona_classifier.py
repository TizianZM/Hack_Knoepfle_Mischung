from dataclasses import dataclass

from .events import JourneyEvent
from .personas import FRANZ, JUDITH, PETER, Persona


@dataclass(frozen=True)
class PersonaPrediction:
    persona: Persona
    confidence: float
    reason: str


class PersonaClassifier:
    """
    Rule-based first version of a persona classification layer.

    In production this could be replaced by a learned classifier.
    For the hackathon, the value is transparency: the coach can explain
    why a user looks like Franz, Judith, or Peter based on behavior.
    """

    def predict(self, event: JourneyEvent) -> PersonaPrediction:
        franz_score = 0.0
        judith_score = 0.0
        peter_score = 0.0

        # Franz: online-first, comparison-heavy, price-sensitive
        if event.hovers.get("price", 0) >= 3:
            franz_score += 0.25

        if event.repeated_changes >= 2:
            franz_score += 0.25

        if event.back_nav_count > 0:
            franz_score += 0.20

        if event.selected_tariff == "Optimal":
            franz_score += 0.10

        if event.hovers.get("cancel", 0) >= 1:
            franz_score += 0.15

        if (
            event.initial_price is not None
            and event.final_price is not None
            and event.final_price > event.initial_price * 1.10
        ):
            franz_score += 0.25

        # Judith: high-intent, value-seeking, needs reassurance
        if event.selected_tariff == "Optimal":
            judith_score += 0.25

        if 75 <= event.dwell_seconds < 130:
            judith_score += 0.20

        if event.step == "step7_final_price":
            judith_score += 0.20

        if event.hovers.get("price", 0) >= 2:
            judith_score += 0.10

        if event.repeated_changes <= 1 and event.back_nav_count == 0:
            judith_score += 0.10

        # Peter: overwhelmed, guidance-seeking, lower digital confidence
        if event.dwell_seconds >= 120:
            peter_score += 0.30

        if event.selected_tariff == "Start":
            peter_score += 0.25

        if event.repeated_changes >= 2 and event.back_nav_count == 0:
            peter_score += 0.20

        if event.hovers.get("price", 0) <= 2 and event.dwell_seconds >= 100:
            peter_score += 0.15

        if event.step == "step4_price" and event.selected_tariff == "Start":
            peter_score += 0.15

        scores = {
            "Franz": franz_score,
            "Judith": judith_score,
            "Peter": peter_score,
        }

        winner = max(scores, key=scores.get)
        winning_score = scores[winner]
        total_score = sum(scores.values())

        if total_score <= 0:
            return PersonaPrediction(
                persona=JUDITH,
                confidence=0.34,
                reason="insufficient behavioral evidence; defaulting to balanced hybrid persona",
            )

        confidence = round(winning_score / total_score, 2)

        if winner == "Franz":
            return PersonaPrediction(
                persona=FRANZ,
                confidence=confidence,
                reason="comparison-heavy online behavior with price sensitivity signals",
            )

        if winner == "Judith":
            return PersonaPrediction(
                persona=JUDITH,
                confidence=confidence,
                reason="high-intent behavior with reassurance and value-checking signals",
            )

        return PersonaPrediction(
            persona=PETER,
            confidence=confidence,
            reason="overwhelm or guidance-seeking behavior with low self-service confidence",
        )