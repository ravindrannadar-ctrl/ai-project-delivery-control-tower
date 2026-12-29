import streamlit as st
from data.calculations import compute_portfolio_kpis
from ui.components import render_section_header, render_kpi_card
from ui.charts import financial_spend_chart


def render_financial_tracking(data: dict) -> None:
    render_section_header("Financial Performance & Budget Control", "BUDGET • ACTUALS • FAC")
    kpis = compute_portfolio_kpis(data)
    df = data["projects"]

    f1, f2, f3, f4 = st.columns(4)
    with f1:
        render_kpi_card("Approved Budget", f"${kpis['total_budget']/1e6:.2f}M", "Total Baseline", "#a855f7")
    with f2:
        render_kpi_card("Actual Spend", f"${kpis['actual_spend']/1e6:.2f}M", "YTD Expenditure", "#00f0ff")
    with f3:
        render_kpi_card("Forecast (FAC)", f"${kpis['forecast_cost']/1e6:.2f}M", "Projected Total", "#f59e0b")
    with f4:
        var_m = kpis["budget_variance"] / 1e6
        render_kpi_card("Net Variance", f"${var_m:+.2f}M", "Overrun" if var_m < 0 else "Under Budget", "#ef4444" if var_m < 0 else "#10b981")

    st.plotly_chart(financial_spend_chart(df), use_container_width=True)

    if not df.empty:
        fin_df = df[["code", "name", "business_unit", "budget", "actual_spend", "forecast_cost"]].copy()
        fin_df["variance"] = fin_df["budget"] - fin_df["forecast_cost"]
        st.dataframe(fin_df, use_container_width=True, hide_index=True)
