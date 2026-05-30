import sys
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.personas import PERSONAS
from src.coach import ConversionCoach
from src.simulator import JourneySimulator

N = 10000
coach = ConversionCoach()

for persona in PERSONAS:
    sim = JourneySimulator(seed=123, coach=coach)
    results = Counter()
    for _ in range(N):
        _, stage = sim.run(persona)
        results[stage] += 1

    print()
    print(persona.name, "WITH COACH")
    for stage, count in results.items():
        print(stage, round(count / N * 100, 2), "%")