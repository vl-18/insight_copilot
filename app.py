import streamlit as st
from orchestration.pipeline import run_ingestion_pipeline

st.set_page_config(page_title="InsightPilot", layout="wide")

st.title("🚀 InsightPilot")
st.subheader("Upload your data to generate insights")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)

if uploaded_file:
    artifact = run_ingestion_pipeline(uploaded_file)

    st.success("Data uploaded successfully!")

    st.markdown("### Dataset Preview")
    st.dataframe(artifact.dataframe.head())

    st.markdown("### Schema Information")
    st.json({
        "row_count": artifact.schema.row_count,
        "columns": artifact.schema.columns,
        "missing_values": artifact.schema.missing_values
    })

    if artifact.warnings:
        st.warning("Warnings:")
        for w in artifact.warnings:
            st.write(f"- {w}")
