.PHONY: install test report variants baseline coach demo dashboard all quick

install:
	pip install -r requirements.txt

test:
	PYTHONPATH=. pytest -v

report:
	PYTHONPATH=. python experiments/run_report.py

variants:
	PYTHONPATH=. python experiments/run_lvl_2_variants.py

baseline:
	PYTHONPATH=. python experiments/run_baseline.py

coach:
	PYTHONPATH=. python experiments/run_coach.py

demo:
	PYTHONPATH=. python experiments/run_demo_output.py

dashboard:
	streamlit run src/dashboard.py

quick:
	PYTHONPATH=. pytest -v
	PYTHONPATH=. python experiments/run_demo_output.py

all:
	PYTHONPATH=. pytest -v
	PYTHONPATH=. python experiments/run_report.py
	PYTHONPATH=. python experiments/run_lvl_2_variants.py
