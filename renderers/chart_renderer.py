import streamlit as st
import pandas as pd
from typing import List

from schemas.eda_plan_schema import ChartPlan  # adjust import if needed


class ChartRenderer:
    def render(self, charts: List[ChartPlan], df: pd.DataFrame):
        if not charts:
            st.info("No charts recommended by the system.")
            return

        st.subheader("📊 Charts & Visual Analysis")

        for chart in charts:
            self._render_single_chart(chart, df)

    def _render_single_chart(self, chart: ChartPlan, df: pd.DataFrame):
        st.markdown(f"**{chart.purpose}**")

        # Safety checks
        if chart.x not in df.columns or chart.y not in df.columns:
            st.warning(
                f"Cannot render chart: `{chart.x}` or `{chart.y}` not in dataset"
            )
            return

        # Grouped charts
        if chart.group_by and chart.group_by in df.columns:
            grouped_df = df[[chart.x, chart.y, chart.group_by]].dropna()

            if chart.type == "line":
                st.line_chart(
                    grouped_df,
                    x=chart.x,
                    y=chart.y,
                    color=chart.group_by,
                )

            elif chart.type == "bar":
                agg = grouped_df.groupby(chart.group_by)[chart.y].mean()
                st.bar_chart(agg)

        # Ungrouped charts
        else:
            simple_df = df[[chart.x, chart.y]].dropna()

            if chart.type == "line":
                st.line_chart(simple_df, x=chart.x, y=chart.y)

            elif chart.type == "bar":
                st.bar_chart(simple_df.set_index(chart.x)[chart.y])
