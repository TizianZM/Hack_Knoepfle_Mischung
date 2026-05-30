from dataclasses import dataclass


@dataclass
class DetectionResult:
    signals: list[str]
    risk_score: float


class DetectionLayer:
    def detect(self, persona, event):
        signals = []
        risk_score = 0.0

        if event.step in ["step1_scope", "step2_person"]:
            if getattr(event, "selected_path", None) == "hospital":
                signals.append("out_of_scope_hospital")
                risk_score = 1.0

            if getattr(event, "selected_person", None) == "other_persons":
                signals.append("out_of_scope_other_persons")
                risk_score = 1.0

        if event.step == "step4_price":
            if getattr(event, "dwell_seconds", 0) >= 45:
                signals.append("long_dwell_on_price")
                risk_score += 0.25

            if getattr(event, "back_nav_count", 0) > 0:
                signals.append("backward_scroll_or_navigation")
                risk_score += 0.25

            if event.hovers.get("price", 0) >= 3:
                signals.append("price_hover_pattern")
                risk_score += 0.20

            if getattr(event, "selected_tariff", None) in ["Opt. Plus", "Premium"]:
                signals.append("advisor_required_tariff_selected")
                risk_score = 1.0

        if event.step == "step7_final_price":
            initial = getattr(event, "initial_price", None)
            final = getattr(event, "final_price", None)

            if initial and final and final > initial:
                signals.append("price_gap")
                risk_score += 0.30

            if getattr(event, "dwell_seconds", 0) >= 15:
                signals.append("final_price_hesitation")
                risk_score += 0.25

            if event.hovers.get("cancel", 0) > 0:
                signals.append("near_abandonment")
                risk_score += 0.30

        return DetectionResult(
            signals=signals,
            risk_score=round(min(risk_score, 1.0), 2),
        )