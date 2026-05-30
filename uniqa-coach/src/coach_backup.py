from .decision_layer import DecisionLayer
from .detection_layer import DetectionLayer
from .events import JourneyEvent
from .personas import Persona


class ConversionCoach:
    def __init__(self) -> None:
        self.detection_layer = DetectionLayer()
        self.decision_layer = DecisionLayer()

    def apply(self, persona: Persona, event: JourneyEvent):
        detection = self.detection_layer.detect(persona, event)
        decision = self.decision_layer.decide(persona, event, detection)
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