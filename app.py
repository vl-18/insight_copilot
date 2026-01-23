# Streamlit App for Insight Pilot

import streamlit as st
import pandas as pd
import json

from agents.problem_understanding import ProblemUnderstandingAgent
from agents.eda_planner import EDAPlanningAgent
from agents.insight_generator import InsightGenerationAgent
from agents.critic_agent import CriticAgent

st.set_page_config(page_title="Insight Pilot", layout="wide")

st.title("🧭 Insight Pilot – Agentic Data Insights")
st.markdown("Upload your data, describe your question (optional), and let agents generate insights.")

# -------------------------------
# Sidebar – Data Upload
# -------------------------------
st.sidebar.header("📂 Upload Data")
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
    "What do you want to understand? (e.g., Why are sales declining in the north region?)",
    height=100,
)

# -------------------------------
# Preview Data
# -------------------------------
if df is not None:
    st.header("📊 Data Preview")
    st.dataframe(df.head())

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
if st.button("🚀 Generate Insights"):
    with st.spinner("Running agent pipeline..."):
        # 1. Problem Understanding
        problem_agent = ProblemUnderstandingAgent()
        problem = problem_agent.run(user_problem)

        # 2. EDA Planning
        eda_agent = EDAPlanningAgent()
        eda_plan = eda_agent.run(problem, dataset_schema)

        # 3. Insight Generation
        insight_agent = InsightGenerationAgent()
        insights = insight_agent.run(eda_plan, df, dataset_summary)

        # 4. Critic Agent
        critic_agent = CriticAgent()
        final_output = critic_agent.run(problem, eda_plan, insights)

    # -------------------------------
    # Display Results
    # -------------------------------
    st.success("Insights generated successfully")

    st.subheader("🧩 Problem Understanding")
    st.json(problem.model_dump())

    st.subheader("📐 EDA Plan")
    st.json(eda_plan.model_dump())

    st.subheader("💡 Validated Insights")
    for ins in final_output.validated_insights:
        st.markdown(f"### 🔹 {ins.title}")
        st.write(ins.final_decision)
        st.write(f"**Why it matters:** {ins.reasoning}")
        st.write(f"**Impact score:** {ins.impact_score}")
        st.write(f"**Confidence:** {ins.confidence_adjusted}")


    if final_output.rejected_insights:
        st.subheader("🚫 Rejected Insights")
        for r in final_output["rejected_insights"]:
            st.write(f"- {r.reason}")

    st.subheader("⚠️ Assumptions & Limitations")
    st.write(final_output.assumptions_and_limitations)