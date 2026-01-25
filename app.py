# Streamlit App for Insight Pilot

import streamlit as st
import pandas as pd

from agents.problem_understanding import ProblemUnderstandingAgent
from agents.eda_planner import EDAPlanningAgent
from agents.insight_generator import InsightGenerationAgent
from agents.critic_agent import CriticAgent
from renderers.chart_renderer import ChartRenderer


# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Insight Pilot",
    layout="wide",
    initial_sidebar_state="expanded",
)

# with open("styles.css") as f:
#     st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("🧭 Insight Pilot")
st.caption("Agentic system for turning raw data into validated business insights")

st.divider()

# -------------------------------
# Sidebar – Data Upload
# -------------------------------
st.sidebar.header("📂 Data Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx"],
)

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.sidebar.success("Data uploaded successfully")
else:
    df = None

# -------------------------------
# User Problem Input
# -------------------------------
st.header("🧠 Business Question (Optional)")
user_problem = st.text_area(
    "Describe the business question or leave empty for auto-exploration",
    placeholder="e.g. Why are sales declining in the North region?",
    height=100,
)

# -------------------------------
# Data Preview
# -------------------------------
if df is not None:
    with st.container(border=True):
        st.subheader("📊 Data Preview")

        col1, col2 = st.columns([3, 1])
        with col1:
            st.dataframe(df.head(), use_container_width=True)

        with col2:
            st.metric("Rows", len(df))
            st.metric("Columns", len(df.columns))

    dataset_schema = {
        "columns": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "row_count": len(df),
    }

    dataset_summary = {
        "numeric_columns": df.select_dtypes(include="number").columns.tolist(),
        "categorical_columns": df.select_dtypes(exclude="number").columns.tolist(),
    }
else:
    st.warning("Please upload a dataset to continue")
    st.stop()

# -------------------------------
# Run Agents
# -------------------------------
if st.button("🚀 Generate Insights", type="primary"):

    with st.status("Running agent pipeline...", expanded=True) as status:

        # 1. Problem Understanding
        status.write("🧠 Understanding the problem")
        problem_agent = ProblemUnderstandingAgent()
        problem = problem_agent.run(user_problem)

        # 2. EDA Planning
        status.write("📐 Planning exploratory analysis")
        eda_agent = EDAPlanningAgent()
        eda_plan = eda_agent.run(problem, dataset_schema)

        # 3. Insight Generation
        status.write("💡 Generating insights from data")
        insight_agent = InsightGenerationAgent()
        insights = insight_agent.run(eda_plan, df, dataset_summary)

        # 4. Critic Agent
        status.write("🧪 Validating insights")
        critic_agent = CriticAgent()
        final_output = critic_agent.run(problem, eda_plan, insights)

        status.update(label="Pipeline complete", state="complete")

    st.success("Insights generated successfully")

    # -------------------------------
    # Problem Understanding
    # -------------------------------
    with st.container(border=True):
        st.subheader("🧩 Problem Understanding")

        with st.expander("View structured output"):
            st.json(problem.model_dump())

    # -------------------------------
    # EDA Plan
    # -------------------------------
    with st.container(border=True):
        st.subheader("📐 EDA Plan")

        with st.expander("View EDA plan JSON"):
            st.json(eda_plan.model_dump())

    # -------------------------------
    # Charts
    # -------------------------------
    with st.container(border=True):
        st.subheader("📊 Visual Analysis")

        chart_renderer = ChartRenderer()
        chart_renderer.render(eda_plan.charts, df)

    # -------------------------------
    # Validated Insights
    # -------------------------------
    st.subheader("💡 Validated Insights")

    for ins in final_output.validated_insights:
        with st.container(border=True):
            st.markdown(f"### 🔹 {ins.title}")

            col1, col2 = st.columns(2)
            with col1:
                st.write("**Decision:**", ins.final_decision)
                st.write("**Impact Score:**", round(ins.impact_score, 2))

            with col2:
                st.write("**Confidence:**", round(ins.confidence_adjusted, 2))

            st.markdown("**Reasoning**")
            st.write(ins.reasoning)

    # -------------------------------
    # Rejected Insights
    # -------------------------------
    if final_output.rejected_insights:
        with st.container(border=True):
            st.subheader("🚫 Rejected Insights")

            for r in final_output.rejected_insights:
                st.markdown(f"- **{r.title}**")
                st.caption(r.reason)

    # -------------------------------
    # Assumptions & Limitations
    # -------------------------------
    with st.container(border=True):
        st.subheader("⚠️ Assumptions & Limitations")
        for a in final_output.assumptions_and_limitations:
            st.markdown(f"- {a}")
