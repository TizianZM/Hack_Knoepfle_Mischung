from dataclasses import dataclass


@dataclass(frozen=True)
class Persona:
    name: str
    segment: str
    traffic_share: float
    step4_dropoff: float
    step7_dropoff: float
    price_sensitivity: float
    digital_affinity: float
    service_need: float
    trust_need: float
    complexity_tolerance: float
    preferred_tariff: str


JUDITH = Persona(
    name="Judith",
    segment="Rising Hybrids",
    traffic_share=0.30,
    step4_dropoff=0.65,
    step7_dropoff=0.50,
    price_sensitivity=0.78,
    digital_affinity=0.58,
    service_need=0.76,
    trust_need=0.90,
    complexity_tolerance=0.62,
    preferred_tariff="Optimal",
)


FRANZ = Persona(
    name="Franz",
    segment="Online Affine",
    traffic_share=0.50,
    step4_dropoff=0.45,
    step7_dropoff=0.60,
    price_sensitivity=0.85,
    digital_affinity=0.94,
    service_need=0.16,
    trust_need=0.35,
    complexity_tolerance=0.85,
    preferred_tariff="Optimal",
)


PETER = Persona(
    name="Peter",
    segment="Service Affine",
    traffic_share=0.20,
    step4_dropoff=0.80,
    step7_dropoff=0.30,
    price_sensitivity=0.63,
    digital_affinity=0.39,
    service_need=0.61,
    trust_need=0.70,
    complexity_tolerance=0.28,
    preferred_tariff="Start",
)


PERSONAS = [FRANZ, JUDITH, PETER]