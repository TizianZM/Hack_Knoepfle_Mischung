import json
from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="UNIQA Conversion Coach Dashboard",
    page_icon="🧾",
    layout="wide",
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_PATH = PROJECT_ROOT / "outputs" / "results.json"


STAGE_LABELS = {
    "step4_price": "Step 4: Initial price / tariff selection",
    "step6_health_questions": "Step 6: Health questions / data friction",
    "step7_final_price": "Step 7: Final price",
    "advisor_exit": "Advisor exit",
    "conversion": "Online conversion",
}


def pct(value):
    return f"{value:.2f}%"


def get_stage_label(stage):
    return STAGE_LABELS.get(stage, stage)


def load_results():
    if not RESULTS_PATH.exists():
        st.error(f"No results.json found at: {RESULTS_PATH}")
        st.code(
            "python experiments/run_report.py\n"
            "streamlit run src/dashboard.py"
        )
        st.stop()

    with RESULTS_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def infer_dropoffs_from_personas(personas, stages):
    baseline = {stage: 0.0 for stage in stages}
    coach = {stage: 0.0 for stage in stages}

    if not personas:
        return baseline, coach

    weight = 1 / len(personas)

    for _, data in personas.items():
        baseline_stages = data.get("baseline_stages", {})
        coach_stages = data.get("coach_stages", {})

        for stage in stages:
            baseline[stage] += baseline_stages.get(stage, 0.0) * weight
            coach[stage] += coach_stages.get(stage, 0.0) * weight

    return baseline, coach


results = load_results()

overall = results["overall"]
personas = results["personas"]
strategies = results["strategies"]

stages = results.get(
    "stages",
    [
        "step4_price",
        "step6_health_questions",
        "step7_final_price",
        "advisor_exit",
        "conversion",
    ],
)


st.title("🧾 UNIQA Conversion Coach Dashboard")
st.caption("Live simulation dashboard based on outputs/results.json")


st.header("Overall Results")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Baseline Conversion", pct(overall["baseline_conversion"]))
col2.metric("With Coach", pct(overall["coach_conversion"]))
col3.metric("Conversion Uplift", f"+{overall['uplift']:.1f}%")
col4.metric("Annoyance Rate", f"{overall['annoyance']:.1f}%")


if "scope_note" in results:
    st.info(results["scope_note"])
else:
    st.info(
        "Scope note: step5_addons belongs to the hospital/Sonderklasse path "
        "and is intentionally excluded from the online-purchasable coaching scope."
    )


st.divider()


tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Baseline vs Coach",
        "Drop-offs",
        "Personas",
        "Strategies",
        "Intervention Quality",
    ]
)


with tab1:
    st.subheader("Baseline vs Coach Conversion")

    overall_df = pd.DataFrame(
        {
            "Scenario": ["Baseline", "With Coach"],
            "Conversion": [
                overall["baseline_conversion"],
                overall["coach_conversion"],
            ],
        }
    )

    st.dataframe(
        overall_df,
        use_container_width=True,
        hide_index=True,
    )

    st.bar_chart(overall_df, x="Scenario", y="Conversion")

    st.markdown(
        f"""
        The Conversion Coach increases simulated online conversion from
        **{overall['baseline_conversion']:.2f}%** to
        **{overall['coach_conversion']:.2f}%**.

        This equals a simulated uplift of **+{overall['uplift']:.1f}%**.
        """
    )


with tab2:
    st.subheader("Drop-off / Outcome Comparison")

    baseline_dropoffs = overall.get("baseline_dropoffs")
    coach_dropoffs = overall.get("coach_dropoffs")

    if not baseline_dropoffs or not coach_dropoffs:
        inferred_baseline, inferred_coach = infer_dropoffs_from_personas(
            personas,
            stages,
        )

        baseline_dropoffs = inferred_baseline
        coach_dropoffs = inferred_coach

        st.warning(
            "Drop-off data was not found directly under overall results. "
            "The dashboard inferred it from persona-level stage data. "
            "For best results, re-run python experiments/run_report.py."
        )

    dropoff_rows = []

    for stage in stages:
        baseline_value = baseline_dropoffs.get(stage, 0.0)
        coach_value = coach_dropoffs.get(stage, 0.0)

        dropoff_rows.append(
            {
                "Stage": get_stage_label(stage),
                "Baseline": baseline_value,
                "With Coach": coach_value,
                "Delta": coach_value - baseline_value,
            }
        )

    dropoff_df = pd.DataFrame(dropoff_rows)

    st.dataframe(
        dropoff_df,
        use_container_width=True,
        hide_index=True,
    )

    chart_df = dropoff_df.set_index("Stage")[["Baseline", "With Coach"]]

    st.bar_chart(chart_df)

    st.markdown(
        """
        `Step 6: Health questions / data friction` represents mid-funnel friction
        on the in-scope online path. `step5_addons` is intentionally excluded
        because it belongs to the hospital/Sonderklasse advisor path.
        """
    )


with tab3:
    st.subheader("Conversion by Persona")

    persona_rows = []

    for name, data in personas.items():
        persona_rows.append(
            {
                "Persona": name,
                "Baseline": data["baseline"],
                "Coach": data["coach"],
                "Uplift": data["uplift"],
            }
        )

    persona_df = pd.DataFrame(persona_rows)

    st.dataframe(
        persona_df,
        use_container_width=True,
        hide_index=True,
    )

    st.bar_chart(
        persona_df.set_index("Persona")[["Baseline", "Coach"]],
    )

    if not persona_df.empty:
        best_persona = persona_df.sort_values(
            "Uplift",
            ascending=False,
        ).iloc[0]

        st.success(
            f"Highest relative uplift: {best_persona['Persona']} "
            f"with +{best_persona['Uplift']:.1f}%."
        )


with tab4:
    st.subheader("Intervention Strategy Comparison")

    strategy_rows = []

    for name, data in strategies.items():
        strategy_rows.append(
            {
                "Strategy": name,
                "Conversion": data["conversion"],
                "Uplift": data["uplift"],
                "Annoyance": data["annoyance"],
                "Precision": data["precision"],
                "Recall": data["recall"],
            }
        )

    strategy_df = pd.DataFrame(strategy_rows)

    st.dataframe(
        strategy_df,
        use_container_width=True,
        hide_index=True,
    )

    st.bar_chart(
        strategy_df,
        x="Strategy",
        y="Conversion",
    )

    if not strategy_df.empty:
        best_strategy = strategy_df.sort_values(
            "Conversion",
            ascending=False,
        ).iloc[0]

        st.success(
            f"Best strategy: {best_strategy['Strategy']} "
            f"with {best_strategy['Conversion']:.2f}% conversion."
        )


with tab5:
    st.subheader("Intervention Quality")

    col1, col2, col3 = st.columns(3)

    col1.metric("Precision", f"{overall['precision']:.1f}%")
    col2.metric("Recall", f"{overall['recall']:.1f}%")
    col3.metric("Annoyance Rate", f"{overall['annoyance']:.1f}%")

    metrics_df = pd.DataFrame(
        {
            "Metric": ["Precision", "Recall", "Annoyance Rate"],
            "Value": [
                overall["precision"],
                overall["recall"],
                overall["annoyance"],
            ],
        }
    )

    st.dataframe(
        metrics_df,
        use_container_width=True,
        hide_index=True,
    )

    st.bar_chart(metrics_df, x="Metric", y="Value")

    st.markdown(
        """
        High precision means the coach mostly intervenes when users actually need help.
        Low annoyance means the coach rarely interrupts users who would have converted anyway.
        """
    )


st.divider()


st.header("Run Information")

col1, col2, col3 = st.columns(3)

col1.metric("Simulation Runs per Persona", f"{results['n']:,}")
col2.metric("Seed", results["seed"])
col3.metric("Data Source", "outputs/results.json")


st.markdown(
    """
    Re-run the simulation to refresh this dashboard:

    ```bash
    python experiments/run_report.py
    streamlit run src/dashboard.py
    ```
    """
)