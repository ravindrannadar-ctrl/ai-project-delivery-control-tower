import streamlit as st
import pandas as pd
from data.calculations import compute_portfolio_kpis
from ui.components import render_kpi_card, render_section_header
from ui.charts import (
    portfolio_health_gauge,
    planned_vs_actual_chart,
    sprint_velocity_chart,
    resource_capacity_chart,
    risk_heatmap_chart,
    financial_spend_chart,
    strategic_alignment_chart,
)


def render_dashboard(data: dict) -> None:
    kpis = compute_portfolio_kpis(data)
    df = data["projects"]
    raid = data["raid"]
    res = data["resources"]
    sprints = data["sprints"]
    activity = data["activity"]

    # ROW 1 – EXECUTIVE SUMMARY
    render_section_header("Executive Summary", "ROW 1 • LIVE TELEMETRY")
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1:
        render_kpi_card("Overall Portfolio Health", f"{kpis['portfolio_health']}%", "Weighted Index", "#00f0ff")
    with c2:
        render_kpi_card("Projects On Track", str(kpis["on_track"]), "Green RAG", "#10b981")
    with c3:
        render_kpi_card("Projects At Risk", str(kpis["at_risk"]), "Amber RAG", "#f59e0b")
    with c4:
        render_kpi_card("Projects Off Track", str(kpis["off_track"]), "Red RAG • Escalated", "#ef4444")
    with c5:
        render_kpi_card("Strategic Alignment", f"{kpis['strategic_alignment']}%", "Target ≥ 85%", "#a855f7")
    with c6:
        render_kpi_card("Total Active Projects", str(kpis["total_projects"]), "Filtered Scope", "#00f0ff")

    g_col, esc_col = st.columns([1.1, 1.9])
    with g_col:
        st.plotly_chart(portfolio_health_gauge(kpis["portfolio_health"]), use_container_width=True)
    with esc_col:
        st.markdown('<div class="glass-card"><div class="kpi-label">TOP ESCALATIONS & CRITICAL ALERTS</div>', unsafe_allow_html=True)
        escalations = df[df["rag_status"].isin(["Red", "Amber"])].sort_values("health_score").head(4)
        if escalations.empty:
            st.markdown('<div class="list-item list-item-green">No active Red/Amber escalations in current filter.</div>', unsafe_allow_html=True)
        else:
            for _, row in escalations.iterrows():
                css_cls = "list-item-red" if row["rag_status"] == "Red" else "list-item-amber"
                var_pct = round(row["actual_progress"] - row["planned_progress"], 1)
                st.markdown(
                    f'<div class="list-item {css_cls}">'
                    f'<strong>{row["code"]} • {row["name"]}</strong> ({row["rag_status"]})<br/>'
                    f'<span style="color:#94a3b8;">PM: {row["manager"]} | Health: {row["health_score"]}% | '
                    f'Schedule Var: {var_pct:+}% | FAC: ${row["forecast_cost"]/1e6:.2f}M</span></div>',
                    unsafe_allow_html=True,
                )
        st.markdown("</div>", unsafe_allow_html=True)

    # ROW 2 – DELIVERY PERFORMANCE
    render_section_header("Delivery Performance", "ROW 2 • SCHEDULE & VELOCITY")
    d1, d2, d3, d4 = st.columns(4)
    with d1:
        render_kpi_card("Schedule Variance", f"{kpis['schedule_variance']:+}%", "Actual vs Planned", "#f59e0b" if kpis["schedule_variance"] < 0 else "#10b981")
    with d2:
        render_kpi_card("Cost Variance", f"{kpis['cost_variance']:+}%", "Budget vs FAC", "#ef4444" if kpis["cost_variance"] < 0 else "#10b981")
    with d3:
        render_kpi_card("Milestone Achievement", f"{kpis['milestone_achievement']}%", "Completed Milestones", "#00f0ff")
    with d4:
        render_kpi_card("Delivery Predictability", f"{kpis['delivery_predictability']}%", "Sprint Commitment", "#a855f7")

    dc1, dc2 = st.columns(2)
    with dc1:
        st.plotly_chart(planned_vs_actual_chart(df), use_container_width=True)
    with dc2:
        st.plotly_chart(sprint_velocity_chart(sprints), use_container_width=True)

    # ROW 3 – RESOURCE & CAPACITY
    render_section_header("Resource & Capacity", "ROW 3 • WORKFORCE TELEMETRY")
    r_left, r_right = st.columns([1.5, 1.0])
    with r_left:
        st.plotly_chart(resource_capacity_chart(res), use_container_width=True)
    with r_right:
        render_kpi_card(
            "Overall Resource Utilisation",
            f"{kpis['resource_utilisation']}%",
            f"Demand: {kpis['total_demand']:,.0f}h vs Cap: {kpis['total_capacity']:,.0f}h",
            "#f59e0b" if kpis["resource_utilisation"] > 90 else "#10b981",
        )
        st.markdown('<div class="glass-card" style="margin-top:10px;"><div class="kpi-label">SKILL GAPS & BOTTLENECKS</div>', unsafe_allow_html=True)
        if not res.empty:
            bottlenecks = res[res["bottleneck_level"].isin(["Critical", "High"])]
            for _, r in bottlenecks.iterrows():
                cls = "list-item-red" if r["bottleneck_level"] == "Critical" else "list-item-amber"
                st.markdown(
                    f'<div class="list-item {cls}"><strong>{r["team_name"]}</strong> ({r["bottleneck_level"]})<br/>'
                    f'<span style="color:#94a3b8;">Skill Gap: {r["skill_gap"]} | Demand: {r["demand_hrs"]:.0f}h</span></div>',
                    unsafe_allow_html=True,
                )
        st.markdown("</div>", unsafe_allow_html=True)

    # ROW 4 – RISK, ISSUES & GOVERNANCE
    render_section_header("Risk, Issues & Governance", "ROW 4 • RAID & COMPLIANCE")
    rg1, rg2, rg3, rg4 = st.columns(4)
    with rg1:
        render_kpi_card("Open Risks", str(kpis["open_risks"]), "Active Mitigation", "#f59e0b")
    with rg2:
        render_kpi_card("Open Issues", str(kpis["open_issues"]), "Requires Resolution", "#ef4444")
    with rg3:
        render_kpi_card("Critical Dependencies", str(kpis["critical_deps"]), "Cross-Project Links", "#a855f7")
    with rg4:
        render_kpi_card("Governance Compliance", f"{kpis['gov_compliance']}%", "Stage-Gate Audit", "#10b981")

    rh1, rh2 = st.columns([1.3, 1.2])
    with rh1:
        st.plotly_chart(risk_heatmap_chart(raid), use_container_width=True)
    with rh2:
        st.markdown('<div class="glass-card"><div class="kpi-label">ACTIVE RAID SUMMARY (TOP ITEMS)</div>', unsafe_allow_html=True)
        open_raid = raid[raid["status"] == "Open"].head(4) if not raid.empty else pd.DataFrame()
        if open_raid.empty:
            st.markdown('<div class="list-item list-item-green">No open RAID items.</div>', unsafe_allow_html=True)
        else:
            for _, item in open_raid.iterrows():
                cls = "list-item-red" if item["severity"] == "Critical" else "list-item-amber"
                st.markdown(
                    f'<div class="list-item {cls}"><strong>[{item["item_type"]}] {item["title"]}</strong><br/>'
                    f'<span style="color:#94a3b8;">Severity: {item["severity"]} | Owner: {item["owner"]}</span></div>',
                    unsafe_allow_html=True,
                )
        st.markdown("</div>", unsafe_allow_html=True)

    # ROW 5 – FINANCIAL PERFORMANCE
    render_section_header("Financial Performance", "ROW 5 • BUDGET & FORECAST")
    f1, f2, f3, f4 = st.columns(4)
    with f1:
        render_kpi_card("Total Approved Budget", f"${kpis['total_budget']/1e6:.2f}M", "Baseline", "#a855f7")
    with f2:
        render_kpi_card("Actual Expenditure", f"${kpis['actual_spend']/1e6:.2f}M", "YTD Spend", "#00f0ff")
    with f3:
        render_kpi_card("Forecast at Completion", f"${kpis['forecast_cost']/1e6:.2f}M", "Projected FAC", "#f59e0b")
    with f4:
        var_m = kpis["budget_variance"] / 1e6
        render_kpi_card("Budget Variance", f"${var_m:+.2f}M", "Overrun" if var_m < 0 else "Under Budget", "#ef4444" if var_m < 0 else "#10b981")

    st.plotly_chart(financial_spend_chart(df), use_container_width=True)

    # ROW 6 – AGILE / DELIVERY HEALTH
    render_section_header("Agile & Delivery Health", "ROW 6 • ENGINEERING METRICS")
    a1, a2, a3, a4, a5, a6 = st.columns(6)
    with a1:
        render_kpi_card("Sprint Predictability", f"{kpis['sprint_predictability']}%", "Commitment", "#00f0ff")
    with a2:
        render_kpi_card("Avg Team Velocity", f"{kpis['avg_velocity']} pts", "Per Sprint", "#a855f7")
    with a3:
        render_kpi_card("Avg Burndown", f"{kpis['avg_burndown']} pts", "Remaining Avg", "#f59e0b")
    with a4:
        render_kpi_card("Defect Leakage", f"{kpis['defect_leakage']}%", "Prod Escapes", "#ef4444" if kpis["defect_leakage"] > 4 else "#10b981")
    with a5:
        render_kpi_card("Team Health Index", f"{kpis['team_health']}%", "Morale & Flow", "#10b981")
    with a6:
        render_kpi_card("Release Readiness", f"{kpis['release_readiness']}%", "Go-Live Gate", "#00f0ff")

    # ROW 7 – STRATEGIC ALIGNMENT
    render_section_header("Strategic Alignment", "ROW 7 • BUSINESS OUTCOMES")
    st.plotly_chart(strategic_alignment_chart(df), use_container_width=True)

    # BOTTOM SECTION – AI INSIGHTS, RECOMMENDED ACTIONS, RECENT ACTIVITY
    render_section_header("Control Tower Intelligence Feed", "AI INSIGHTS • ACTIONS • ACTIVITY")
    b1, b2, b3 = st.columns(3)

    with b1:
        st.markdown('<div class="glass-card"><div class="kpi-label">1. AI-GENERATED PORTFOLIO INSIGHTS</div>', unsafe_allow_html=True)
        red_cnt = kpis["off_track"]
        over_budget = df[df["forecast_cost"] > df["budget"]]
        st.markdown(
            f'<div class="list-item list-item-purple"><strong>Schedule Risk:</strong> {red_cnt} project(s) are Off Track (Red) with an average portfolio schedule variance of {kpis["schedule_variance"]:+}%.</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="list-item list-item-amber"><strong>Financial Pressure:</strong> {len(over_budget)} project(s) are forecasting above approved budget, driving a net variance of ${kpis["budget_variance"]/1e6:+.2f}M.</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="list-item list-item-green"><strong>High Performers:</strong> {kpis["on_track"]} project(s) are Green with {kpis["gov_compliance"]}% governance compliance.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with b2:
        st.markdown('<div class="glass-card"><div class="kpi-label">2. RECOMMENDED MANAGEMENT ACTIONS</div>', unsafe_allow_html=True)
        st.markdown('<div class="list-item list-item-red"><strong>Immediate:</strong> Convene SteerCo recovery review for Red projects (e.g., PRJ-103 ERP Consolidation & PRJ-110 SOC2).</div>', unsafe_allow_html=True)
        st.markdown('<div class="list-item list-item-amber"><strong>Resource Rebalancing:</strong> Address Critical bottleneck in ERP & Finance Systems (demand exceeds capacity by 250h).</div>', unsafe_allow_html=True)
        st.markdown('<div class="list-item list-item-purple"><strong>Dependency Unblock:</strong> Fast-track PRJ-104 IAM OAuth2 endpoint to unblock PRJ-109 API Gateway.</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with b3:
        st.markdown('<div class="glass-card"><div class="kpi-label">3. RECENT PORTFOLIO ACTIVITY</div>', unsafe_allow_html=True)
        if activity.empty:
            st.markdown('<div class="list-item">No recent activity logged.</div>', unsafe_allow_html=True)
        else:
            for _, act in activity.head(4).iterrows():
                st.markdown(
                    f'<div class="list-item"><strong>{act["action"]}</strong>: {act["entity"]}<br/>'
                    f'<span style="color:#94a3b8;">{act["timestamp"]} • {act["actor"]}</span></div>',
                    unsafe_allow_html=True,
                )
        st.markdown("</div>", unsafe_allow_html=True)
