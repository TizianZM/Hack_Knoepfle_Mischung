from .decision_layer import DecisionLayer
from .detection_layer import DetectionLayer
from .events import JourneyEvent
from .persona_classifier import PersonaClassifier, PersonaPrediction
from .personas import Persona


class ConversionCoach:
    def __init__(
        self,
        strategy: str = "persona_aware",
        classify_persona: bool = False,
    ) -> None:
        self.detection_layer = DetectionLayer()
        self.decision_layer = DecisionLayer(strategy=strategy)
        self.persona_classifier = PersonaClassifier()
        self.classify_persona = classify_persona

        # Last prediction is stored for demo/debug/dashboard explainability.
        self.last_persona_prediction: PersonaPrediction | None = None

    def apply(self, persona: Persona, event: JourneyEvent):
        detection = self.detection_layer.detect(persona, event)

        effective_persona = persona
        self.last_persona_prediction = None

        if self.classify_persona and not detection.out_of_scope:
            self.last_persona_prediction = self.persona_classifier.predict(event)
            effective_persona = self.last_persona_prediction.persona

        decision = self.decision_layer.decide(
            effective_persona,
            event,
            detection,
        )

        return detection, decision

    def adjusted_dropoffs(
        self,
        persona: Persona,
        event4: JourneyEvent,
        event7: JourneyEvent,
    ):
        _, decision4 = self.apply(persona, event4)
        _, decision7 = self.apply(persona, event7)

        return (
            persona.step4_dropoff * decision4.expected_step4_multiplier,
            persona.step7_dropoff * decision7.expected_step7_multiplier,
        )