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
    insured_person: str = "myself"

    # Product selection
    selected_tariff: Optional[str] = None

    # Step 5 add-ons
    selected_addons: List[str] = field(default_factory=list)
    addon_count: int = 0

    # Pricing
    initial_price: float = 68.14
    final_price: Optional[float] = None

    # Health questionnaire
    health_answers_complete: bool = True