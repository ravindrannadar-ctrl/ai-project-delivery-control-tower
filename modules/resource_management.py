import streamlit as st
from data.calculations import compute_portfolio_kpis
from ui.components import render_section_header, render_kpi_card
from ui.charts import resource_capacity_chart


def render_resource_management(data: dict) -> None:
    render_section_header("Resource & Capacity Management", "UTILISATION • SKILL GAPS • BOTTLENECKS")
    kpis = compute_portfolio_kpis(data)
    res = data["resources"]

    c1, c2, c3 = st.columns(3)
    with c1:
        render_kpi_card("Overall Utilisation", f"{kpis['resource_utilisation']}%", "Allocated / Capacity", "#00f0ff")
    with c2:
        render_kpi_card("Total Capacity", f"{kpis['total_capacity']:,.0f} hrs", "Available Pool", "#10b981")
    with c3:
        render_kpi_card("Total Demand", f"{kpis['total_demand']:,.0f} hrs", "Portfolio Demand", "#f59e0b")

    st.plotly_chart(resource_capacity_chart(res), use_container_width=True)
    if not res.empty:
        st.dataframe(res, use_container_width=True, hide_index=True)
