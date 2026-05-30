from dataclasses import dataclass
from typing import List, Optional

from .events import JourneyEvent
from .personas import Persona


@dataclass(frozen=True)
class Detection:
    risk_score: float
    signals: List[str]
    out_of_scope: bool = False
    reason: Optional[str] = None


class DetectionLayer:
    """Detects WHEN the coach should intervene based on behavior signals."""

    def detect(self, persona: Persona, event: JourneyEvent) -> Detection:
        signals: List[str] = []
        score = 0.0

        if event.selected_path in {"hospital", "both"}:
            return Detection(
                risk_score=1.0,
                signals=["hospital_path_selected"],
                out_of_scope=True,
                reason="Hospital coverage requires advisor consultation",
            )

        if event.insured_person == "other_persons":
            return Detection(
                risk_score=1.0,
                signals=["other_persons_selected"],
                out_of_scope=True,
                reason="Insurance for other persons requires advisor consultation",
            )

        if event.selected_tariff in {"Opt. Plus", "OptPlus", "Premium"}:
            return Detection(
                risk_score=1.0,
                signals=["advisor_required_tariff_selected"],
                out_of_scope=True,
                reason="Opt. Plus and Premium require advisor consultation",
            )

        if event.dwell_seconds >= 75:
            score += 0.25
            signals.append("long_dwell_time")

        if event.back_nav_count > 0:
            score += 0.25
            signals.append("back_navigation")

        if event.repeated_changes >= 2:
            score += 0.15
            signals.append("repeated_changes")

        if event.hovers.get("price", 0) >= 3:
            score += 0.20
            signals.append("price_hover_pattern")

        if event.hovers.get("cancel", 0) >= 1:
            score += 0.25
            signals.append("cancel_hover")

        if event.step == "step5_addons":
            if event.dwell_seconds >= 60:
                score += 0.20
                signals.append("addon_long_dwell_time")

            if event.repeated_changes >= 2:
                score += 0.20
                signals.append("addon_repeated_changes")

            if event.addon_count >= 2:
                score += 0.15
                signals.append("multiple_addons_selected")

            if persona.complexity_tolerance < 0.4:
                score += 0.20
                signals.append("addon_complexity_risk")

        if (
            event.initial_price is not None
            and event.final_price is not None
            and event.final_price > event.initial_price * 1.10
        ):
            score += 0.30
            signals.append("final_price_increase")

        if event.step == "step4_price" and persona.complexity_tolerance < 0.4:
            score += 0.20
            signals.append("persona_complexity_risk")

        return Detection(
            risk_score=round(min(score, 1.0), 2),
            signals=signals,
        )