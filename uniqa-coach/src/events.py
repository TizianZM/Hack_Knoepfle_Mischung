from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class JourneyEvent:
    # Current funnel step
    step: str

    # Behavioral signals
    dwell_seconds: int = 0
    hovers: Dict[str, int] = field(default_factory=dict)
    clicks: List[str] = field(default_factory=list)
    back_nav_count: int = 0
    repeated_changes: int = 0

    # Scope handling
    selected_path: str = "doctor_visits"
    # doctor_visits | hospital | both

    insured_person: str = "myself"
    # myself | other_persons

    # Product selection
    selected_tariff: Optional[str] = None
    # Start | Optimal | Opt. Plus | Premium

    # Pricing
    initial_price: float = 68.14
    final_price: Optional[float] = None

    # Health questionnaire
    health_answers_complete: bool = True