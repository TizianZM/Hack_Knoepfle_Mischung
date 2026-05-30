import sys
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.simulator import JourneySimulator
from src.personas import PERSONAS

N = 10000

for persona in PERSONAS:
    sim = JourneySimulator(seed=123)
    results = Counter()
    for _ in range(N):
        _, stage = sim.run(persona)
        results[stage] += 1

    print()
    print(persona.name)
    for stage, count in results.items():
        print(stage, round(count / N * 100, 2), "%")
