import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.coach import ConversionCoach
from src.events import JourneyEvent
from src.personas import FRANZ, JUDITH, PETER


def describe_event(persona, event):
    if event.step == "step4_price":
        return (
            f'[Step 4] {persona.name} sees tariff prices → dwells {event.dwell_seconds}s '
            f'on {event.selected_tariff} row → starts scrolling back'
        )

    if event.step == "step7_final_price":
        return (
            f'[Step 7] {persona.name} sees final price €{event.final_price:.2f} '
            f'→ hesitates ({event.dwell_seconds}s, '
            f'{event.hovers.get("cancel", 0)} hovers on "Cancel")'
        )

    if event.step == "step1_scope":
        return f'[Step 1] {persona.name} selects "{event.selected_path}" coverage'

    return f"[{event.step}] {persona.name} continues through the journey"


def print_demo(persona, event, detection, decision):
    print()
    print("=" * 70)
    print(f"DEMO JOURNEY: {persona.name} ({persona.segment})")
    print("=" * 70)

    print(describe_event(persona, event))

    print(
        f"[COACH] Detected: {', '.join(detection.signals) or 'no risk signal'}. "
        f"Intervention: {decision.intervention_type}."
    )

    print(f'[COACH] "{decision.message}"')

    if decision.advisor_exit:
        print(f"[Result] {persona.name} is routed to advisor → ADVISOR EXIT")
    else:
        print(f"[Result] {persona.name} continues online → CONTINUE ONLINE")


def main():
    coach = ConversionCoach()

    examples = [
        (
            FRANZ,
            JourneyEvent(
                step="step4_price",
                dwell_seconds=82,
                selected_tariff="Optimal",
                clicks=["Optimal"],
                back_nav_count=1,
                hovers={"price": 4},
            ),
        ),
        (
            JUDITH,
            JourneyEvent(
                step="step7_final_price",
                dwell_seconds=145,
                selected_tariff="Optimal",
                initial_price=68.14,
                final_price=86.90,
                hovers={"price": 5, "cancel": 1},
            ),
        ),
        (
            PETER,
            JourneyEvent(
                step="step1_scope",
                selected_path="hospital",
            ),
        ),
    ]

    for persona, event in examples:
        detection, decision = coach.apply(persona, event)
        print_demo(persona, event, detection, decision)


if __name__ == "__main__":
    main()