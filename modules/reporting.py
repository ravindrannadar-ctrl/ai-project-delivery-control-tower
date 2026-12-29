import streamlit as st
from data.calculations import compute_portfolio_kpis
from ui.components import render_section_header


def render_reporting(data: dict) -> None:
    render_section_header("Executive Reporting & Exports", "STEERCO BRIEFING • CSV EXPORT")
    kpis = compute_portfolio_kpis(data)
    df = data["projects"]

    report_md = f"""# AI PROJECT DELIVERY CONTROL TOWER — EXECUTIVE STEERCO REPORT
**Portfolio Health:** {kpis['portfolio_health']}% | **Active Projects:** {kpis['total_projects']} (Green: {kpis['on_track']}, Amber: {kpis['at_risk']}, Red: {kpis['off_track']})
**Financials:** Approved Budget ${kpis['total_budget']/1e6:.2f}M | Actual Spend ${kpis['actual_spend']/1e6:.2f}M | FAC ${kpis['forecast_cost']/1e6:.2f}M | Variance ${kpis['budget_variance']/1e6:+.2f}M
**Delivery:** Schedule Variance {kpis['schedule_variance']:+}% | Milestone Achievement {kpis['milestone_achievement']}% | Governance Compliance {kpis['gov_compliance']}%
**RAID:** {kpis['open_risks']} Open Risks | {kpis['open_issues']} Open Issues | {kpis['critical_deps']} Critical Dependencies
"""
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(report_md)
    st.markdown("</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.download_button(
            "Download SteerCo Report (Markdown)",
            data=report_md,
            file_name="steerco_executive_report.md",
            mime="text/markdown",
        )
    with c2:
        if not df.empty:
            st.download_button(
                "Download Portfolio Dataset (CSV)",
                data=df.to_csv(index=False),
                file_name="portfolio_projects_export.csv",
                mime="text/csv",
            )
