from src.personas import PERSONAS
from src.simulator import JourneySimulator


def test_simulation_is_reproducible_with_same_seed():
    persona = PERSONAS[0]

    sim_a = JourneySimulator(seed=42)
    sim_b = JourneySimulator(seed=42)

    results_a = [sim_a.run(persona) for _ in range(100)]
    results_b = [sim_b.run(persona) for _ in range(100)]

    assert results_a == results_b


def test_simulation_returns_valid_stage():
    persona = PERSONAS[0]
    sim = JourneySimulator(seed=42)

    converted, stage = sim.run(persona)

    valid_stages = {
        "step4_price",
        "step6_health_questions",
        "step7_final_price",
        "advisor_exit",
        "conversion",
    }

    assert isinstance(converted, bool)
    assert stage in valid_stages