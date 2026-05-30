from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Persona:
    name: str
    segment: str
    traffic_share: float

    # Baseline funnel behavior
    step4_dropoff: float
    step7_dropoff: float

    # Behavioral profile
    price_sensitivity: float
    digital_affinity: float
    service_need: float
    trust_need: float
    complexity_tolerance: float

    # Product preference
    preferred_tariff: str

    # Intent modeling required by the case
    primary_intent: str
    intent_distribution: Dict[str, float]

    # Explanation for reporting / demo
    description: str


JUDITH = Persona(
    name="Judith",
    segment="Rising Hybrids",
    traffic_share=0.30,
    step4_dropoff=0.66,
    step7_dropoff=0.58,
    price_sensitivity=0.78,
    digital_affinity=0.58,
    service_need=0.76,
    trust_need=0.90,
    complexity_tolerance=0.62,
    preferred_tariff="Optimal",
    primary_intent="purchase",
    intent_distribution={
        "purchase": 0.50,
        "orientation": 0.35,
        "comparison": 0.15,
        "price_check": 0.00,
    },
    description=(
        "Trust-driven hybrid customer with real purchase interest, but strong need "
        "for reassurance before committing online. Drops off mainly at the initial "
        "price display if value and trust are not clear."
    ),
)


FRANZ = Persona(
    name="Franz",
    segment="Online Affine",
    traffic_share=0.50,
    step4_dropoff=0.55,
    step7_dropoff=0.78,
    price_sensitivity=0.85,
    digital_affinity=0.94,
    service_need=0.16,
    trust_need=0.35,
    complexity_tolerance=0.85,
    preferred_tariff="Optimal",
    primary_intent="comparison",
    intent_distribution={
        "purchase": 0.25,
        "orientation": 0.00,
        "comparison": 0.60,
        "price_check": 0.15,
    },
    description=(
        "Digitally confident comparison shopper. Wants to complete online, but is "
        "highly price-sensitive and likely to abandon when the final price differs "
        "from the initial estimate."
    ),
)


PETER = Persona(
    name="Peter",
    segment="Service Affine",
    traffic_share=0.20,
    step4_dropoff=0.80,
    step7_dropoff=0.45,
    price_sensitivity=0.63,
    digital_affinity=0.39,
    service_need=0.61,
    trust_need=0.70,
    complexity_tolerance=0.28,
    preferred_tariff="Start",
    primary_intent="orientation",
    intent_distribution={
        "purchase": 0.25,
        "orientation": 0.55,
        "comparison": 0.10,
        "price_check": 0.10,
    },
    description=(
        "Guidance-seeking customer with lower digital confidence. Easily overwhelmed "
        "by complexity and more likely to drop off early unless the online path is "
        "made simple and reassuring."
    ),
)


PERSONAS: List[Persona] = [FRANZ, JUDITH, PETER]


INTENTS = [
    "purchase",
    "orientation",
    "comparison",
    "price_check",
]