import sys
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.simulator import JourneySimulator
from src.personas import PERSONAS


N = 10_000

STAGES = [
    "step4_price",
    "step6_health_questions",
    "step7_final_price",
    "advisor_exit",
    "conversion",
]


for persona in PERSONAS:
    sim = JourneySimulator(seed=42)
    results = Counter(sim.run(persona)[1] for _ in range(N))

    print(f"\n{persona.name} BASELINE")

    for stage in STAGES:
        if results[stage]:
            print(f"{stage}: {results[stage] / N * 100:.2f}%")