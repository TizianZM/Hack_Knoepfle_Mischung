from src.coach import ConversionCoach
from src.events import JourneyEvent
from src.personas import FRANZ


def test_low_risk_event_gets_no_intervention():
    coach = ConversionCoach()

    event = JourneyEvent(
        step="step4_price",
        dwell_seconds=30,
        hovers={"price": 0},
        back_nav_count=0,
        repeated_changes=0,
        selected_tariff="Optimal",
    )

    detection, decision = coach.apply(FRANZ, event)

    assert detection.risk_score < 0.45
    assert decision.intervention_type == "none"
    assert decision.advisor_exit is False


def test_high_risk_event_gets_intervention():
    coach = ConversionCoach()

    event = JourneyEvent(
        step="step4_price",
        dwell_seconds=120,
        hovers={"price": 4},
        back_nav_count=1,
        repeated_changes=2,
        selected_tariff="Optimal",
    )

    detection, decision = coach.apply(FRANZ, event)

    assert detection.risk_score >= 0.45
    assert decision.intervention_type != "none"
    assert decision.advisor_exit is False