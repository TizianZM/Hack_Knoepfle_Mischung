import json
import subprocess
import sys
from pathlib import Path


def test_run_report_creates_results_json():
    project_root = Path(__file__).resolve().parent.parent
    results_path = project_root / "outputs" / "results.json"

    subprocess.run(
        [sys.executable, "experiments/run_report.py"],
        cwd=project_root,
        check=True,
    )

    assert results_path.exists()

    with results_path.open("r", encoding="utf-8") as f:
        results = json.load(f)

    assert "overall" in results
    assert "personas" in results
    assert "strategies" in results
    assert "stages" in results

    overall = results["overall"]

    assert "baseline_conversion" in overall
    assert "coach_conversion" in overall
    assert "uplift" in overall
    assert "annoyance" in overall

    assert isinstance(overall["baseline_conversion"], float)
    assert isinstance(overall["coach_conversion"], float)