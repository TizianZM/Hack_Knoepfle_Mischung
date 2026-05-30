from src.coach import ConversionCoach
from src.events import JourneyEvent
from src.personas import FRANZ


def test_hospital_path_routes_to_advisor():
    coach = ConversionCoach()

    event = JourneyEvent(
        step="step4_price",
        selected_path="hospital",
        selected_tariff="Optimal",
    )

    detection, decision = coach.apply(FRANZ, event)

    assert detection.out_of_scope is True
    assert decision.advisor_exit is True
    assert decision.intervention_type == "advisor_handoff"


def test_other_persons_routes_to_advisor():
    coach = ConversionCoach()

    event = JourneyEvent(
        step="step4_price",
        insured_person="other_persons",
        selected_tariff="Optimal",
    )

    detection, decision = coach.apply(FRANZ, event)

    assert detection.out_of_scope is True
    assert decision.advisor_exit is True
    assert decision.intervention_type == "advisor_handoff"


def test_premium_tariff_routes_to_advisor():
    coach = ConversionCoach()

    event = JourneyEvent(
        step="step4_price",
        selected_tariff="Premium",
    )

    detection, decision = coach.apply(FRANZ, event)

    assert detection.out_of_scope is True
    assert decision.advisor_exit is True
    assert decision.intervention_type == "advisor_handoff"