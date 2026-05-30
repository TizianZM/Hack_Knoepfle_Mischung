from src.events import JourneyEvent
from src.persona_classifier import PersonaClassifier


def test_classifier_detects_franz():
    classifier = PersonaClassifier()

    event = JourneyEvent(
        step="step4_price",
        dwell_seconds=90,
        hovers={"price": 5},
        back_nav_count=1,
        repeated_changes=3,
        selected_tariff="Optimal",
    )

    prediction = classifier.predict(event)

    assert prediction.persona.name == "Franz"


def test_classifier_detects_peter():
    classifier = PersonaClassifier()

    event = JourneyEvent(
        step="step4_price",
        dwell_seconds=140,
        hovers={"price": 1},
        back_nav_count=0,
        repeated_changes=2,
        selected_tariff="Start",
    )

    prediction = classifier.predict(event)

    assert prediction.persona.name == "Peter"
