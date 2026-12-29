import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

DARK_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15, 23, 42, 0.45)",
    font=dict(family="Inter, sans-serif", color="#e2e8f0", size=12),
    margin=dict(l=20, r=20, t=38, b=20),
    xaxis=dict(gridcolor="rgba(148, 163, 184, 0.12)", zerolinecolor="rgba(148, 163, 184, 0.2)"),
    yaxis=dict(gridcolor="rgba(148, 163, 184, 0.12)", zerolinecolor="rgba(148, 163, 184, 0.2)"),
    legend=dict(bgcolor="rgba(0,0,0,0)", orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)


def portfolio_health_gauge(score: float) -> go.Figure:
    color = "#10b981" if score >= 80 else "#f59e0b" if score >= 65 else "#ef4444"
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={"suffix": "%", "font": {"size": 34, "color": "#f8fafc", "family": "Space Grotesk"}},
            title={"text": "Portfolio Health Index", "font": {"size": 14, "color": "#94a3b8"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#64748b"},
                "bar": {"color": color, "thickness": 0.28},
                "bgcolor": "rgba(15,23,42,0.8)",
                "borderwidth": 1,
                "bordercolor": "rgba(0,240,255,0.25)",
                "steps": [
                    {"range": [0, 60], "color": "rgba(239, 68, 68, 0.15)"},
                    {"range": [60, 80], "color": "rgba(245, 158, 11, 0.15)"},
                    {"range": [80, 100], "color": "rgba(16, 185, 129, 0.15)"},
                ],
            },
        )
    )
    fig.update_layout(**DARK_LAYOUT, height=230)
    return fig


def planned_vs_actual_chart(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    if df.empty:
        fig.update_layout(**DARK_LAYOUT, title="Planned vs Actual Progress")
        return fig
    fig.add_trace(go.Bar(name="Planned %", x=df["code"], y=df["planned_progress"], marker_color="#a855f7"))
    fig.add_trace(go.Bar(name="Actual %", x=df["code"], y=df["actual_progress"], marker_color="#00f0ff"))
    fig.update_layout(**DARK_LAYOUT, barmode="group", title="Planned vs Actual Delivery Progress (%)", height=300)
    return fig


def sprint_velocity_chart(sprints: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    if sprints.empty:
        fig.update_layout(**DARK_LAYOUT, title="Sprint Velocity Trend")
        return fig
    agg = sprints.groupby("sprint_name", as_index=False)[["planned_points", "completed_points"]].sum()
    fig.add_trace(go.Scatter(x=agg["sprint_name"], y=agg["planned_points"], mode="lines+markers", name="Planned", line=dict(color="#a855f7", width=3)))
    fig.add_trace(go.Scatter(x=agg["sprint_name"], y=agg["completed_points"], mode="lines+markers", name="Completed", line=dict(color="#00f0ff", width=3)))
    fig.update_layout(**DARK_LAYOUT, title="Sprint Velocity Trend (Story Points)", height=300)
    return fig


def resource_capacity_chart(res: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    if res.empty:
        fig.update_layout(**DARK_LAYOUT, title="Capacity vs Demand")
        return fig
    fig.add_trace(go.Bar(name="Capacity (hrs)", x=res["team_name"], y=res["total_capacity_hrs"], marker_color="#10b981"))
    fig.add_trace(go.Bar(name="Allocated (hrs)", x=res["team_name"], y=res["allocated_hrs"], marker_color="#00f0ff"))
    fig.add_trace(go.Bar(name="Demand (hrs)", x=res["team_name"], y=res["demand_hrs"], marker_color="#f59e0b"))
    fig.update_layout(**DARK_LAYOUT, barmode="group", title="Resource Capacity vs Allocated vs Demand", height=300)
    return fig


def risk_heatmap_chart(raid: pd.DataFrame) -> go.Figure:
    open_r = raid[raid["status"] == "Open"] if not raid.empty else pd.DataFrame()
    if open_r.empty:
        fig = go.Figure()
        fig.update_layout(**DARK_LAYOUT, title="Risk Heatmap (Probability vs Impact)", height=300)
        return fig

    fig = px.scatter(
        open_r,
        x="impact",
        y="probability",
        color="severity",
        size=open_r["probability"] * open_r["impact"],
        hover_name="title",
        color_discrete_map={"Critical": "#ef4444", "High": "#f59e0b", "Medium": "#00f0ff", "Low": "#10b981"},
        range_x=[0.5, 5.5],
        range_y=[0.5, 5.5],
    )
    fig.update_layout(**DARK_LAYOUT, title="Interactive Risk & Issue Heatmap (Prob vs Impact)", height=300)
    fig.update_xaxes(title="Impact (1-5)", dtick=1)
    fig.update_yaxes(title="Probability (1-5)", dtick=1)
    return fig


def financial_spend_chart(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    if df.empty:
        fig.update_layout(**DARK_LAYOUT, title="Budget vs Actual vs Forecast")
        return fig
    fig.add_trace(go.Bar(name="Approved Budget", x=df["code"], y=df["budget"] / 1e6, marker_color="#a855f7"))
    fig.add_trace(go.Bar(name="Actual Spend", x=df["code"], y=df["actual_spend"] / 1e6, marker_color="#00f0ff"))
    fig.add_trace(go.Bar(name="Forecast (FAC)", x=df["code"], y=df["forecast_cost"] / 1e6, marker_color="#f59e0b"))
    fig.update_layout(**DARK_LAYOUT, barmode="group", title="Financial Performance ($ Millions)", height=310)
    return fig


def strategic_alignment_chart(df: pd.DataFrame) -> go.Figure:
    if df.empty:
        fig = go.Figure()
        fig.update_layout(**DARK_LAYOUT, title="Strategic Alignment")
        return fig
    agg = df.groupby("strategic_objective", as_index=False).agg(
        Projects=("id", "count"),
        Avg_Alignment=("strategic_alignment_score", "mean"),
        Budget_M=("budget", lambda s: s.sum() / 1e6),
    )
    fig = px.bar(
        agg,
        x="strategic_objective",
        y="Budget_M",
        color="Avg_Alignment",
        text="Projects",
        color_continuous_scale=["#a855f7", "#00f0ff", "#10b981"],
        title="Strategic Alignment & Investment ($M by Objective)",
    )
    fig.update_layout(**DARK_LAYOUT, height=300)
    return fig
