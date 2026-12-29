from typing import Dict, Any, Tuple
import pandas as pd
from data.database import fetch_df


def load_filtered_data(
    business_unit: str = "All",
    programme: str = "All",
    project_name: str = "All",
) -> Dict[str, pd.DataFrame]:
    projects = fetch_df("SELECT * FROM projects")
    if business_unit != "All":
        projects = projects[projects["business_unit"] == business_unit]
    if programme != "All":
        projects = projects[projects["programme"] == programme]
    if project_name != "All":
        projects = projects[projects["name"] == project_name]

    project_ids = tuple(projects["id"].tolist()) if not projects.empty else (-1,)
    placeholders = ",".join(["?"] * len(project_ids))

    milestones = fetch_df(f"SELECT * FROM milestones WHERE project_id IN ({placeholders})", project_ids)
    raid = fetch_df(f"SELECT * FROM raid_items WHERE project_id IN ({placeholders})", project_ids)
    sprints = fetch_df(f"SELECT * FROM sprints WHERE project_id IN ({placeholders})", project_ids)

    resources = fetch_df("SELECT * FROM resources")
    if business_unit != "All":
        resources = resources[resources["business_unit"] == business_unit]

    activity = fetch_df("SELECT * FROM activity_log ORDER BY id DESC LIMIT 15")
    docs = fetch_df("SELECT * FROM uploaded_documents ORDER BY id DESC")

    return {
        "projects": projects,
        "milestones": milestones,
        "raid": raid,
        "resources": resources,
        "sprints": sprints,
        "activity": activity,
        "docs": docs,
    }


def compute_portfolio_kpis(data: Dict[str, pd.DataFrame]) -> Dict[str, Any]:
    df = data["projects"]
    ms = data["milestones"]
    raid = data["raid"]
    res = data["resources"]
    sprints = data["sprints"]

    if df.empty:
        return {
            "total_projects": 0, "on_track": 0, "at_risk": 0, "off_track": 0,
            "portfolio_health": 0.0, "strategic_alignment": 0.0,
            "planned_progress": 0.0, "actual_progress": 0.0, "schedule_variance": 0.0,
            "cost_variance": 0.0, "milestone_achievement": 0.0, "delivery_predictability": 0.0,
            "resource_utilisation": 0.0, "total_capacity": 0.0, "total_demand": 0.0,
            "open_risks": 0, "open_issues": 0, "critical_deps": 0, "gov_compliance": 0.0,
            "total_budget": 0.0, "actual_spend": 0.0, "forecast_cost": 0.0, "budget_variance": 0.0,
            "sprint_predictability": 0.0, "avg_velocity": 0.0, "avg_burndown": 0.0,
            "defect_leakage": 0.0, "team_health": 0.0, "release_readiness": 0.0,
        }

    total_projects = len(df)
    on_track = int((df["rag_status"] == "Green").sum())
    at_risk = int((df["rag_status"] == "Amber").sum())
    off_track = int((df["rag_status"] == "Red").sum())

    portfolio_health = round(float(df["health_score"].mean()), 1)
    strategic_alignment = round(float(df["strategic_alignment_score"].mean()), 1)

    planned_prog = round(float(df["planned_progress"].mean()), 1)
    actual_prog = round(float(df["actual_progress"].mean()), 1)
    schedule_variance = round(actual_prog - planned_prog, 1)

    total_budget = float(df["budget"].sum())
    actual_spend = float(df["actual_spend"].sum())
    forecast_cost = float(df["forecast_cost"].sum())
    budget_variance = round(total_budget - forecast_cost, 0)
    cost_variance_pct = round(((total_budget - forecast_cost) / total_budget * 100), 1) if total_budget > 0 else 0.0

    ms_done = int((ms["status"] == "Completed").sum()) if not ms.empty else 0
    milestone_achievement = round((ms_done / len(ms) * 100), 1) if not ms.empty else 0.0

    total_cap = float(res["total_capacity_hrs"].sum()) if not res.empty else 0.0
    total_alloc = float(res["allocated_hrs"].sum()) if not res.empty else 0.0
    total_demand = float(res["demand_hrs"].sum()) if not res.empty else 0.0
    resource_utilisation = round((total_alloc / total_cap * 100), 1) if total_cap > 0 else 0.0

    open_raid = raid[raid["status"] == "Open"] if not raid.empty else pd.DataFrame()
    open_risks = int((open_raid["item_type"] == "Risk").sum()) if not open_raid.empty else 0
    open_issues = int((open_raid["item_type"] == "Issue").sum()) if not open_raid.empty else 0
    critical_deps = int((open_raid["item_type"] == "Dependency").sum()) if not open_raid.empty else 0

    gov_compliance = round(float(df["governance_compliance"].mean()), 1)
    team_health = round(float(df["team_health"].mean()), 1)
    release_readiness = round(float(df["release_readiness"].mean()), 1)
    defect_leakage = round(float(df["defect_leakage"].mean()), 2)

    sprint_pred = round(float(sprints["predictability_pct"].mean()), 1) if not sprints.empty else 85.0
    avg_velocity = round(float(sprints["completed_points"].mean()), 1) if not sprints.empty else 42.0
    avg_burndown = round(float(sprints["burndown_remaining"].mean()), 1) if not sprints.empty else 10.0

    return {
        "total_projects": total_projects,
        "on_track": on_track,
        "at_risk": at_risk,
        "off_track": off_track,
        "portfolio_health": portfolio_health,
        "strategic_alignment": strategic_alignment,
        "planned_progress": planned_prog,
        "actual_progress": actual_prog,
        "schedule_variance": schedule_variance,
        "cost_variance": cost_variance_pct,
        "milestone_achievement": milestone_achievement,
        "delivery_predictability": sprint_pred,
        "resource_utilisation": resource_utilisation,
        "total_capacity": total_cap,
        "total_demand": total_demand,
        "open_risks": open_risks,
        "open_issues": open_issues,
        "critical_deps": critical_deps,
        "gov_compliance": gov_compliance,
        "total_budget": total_budget,
        "actual_spend": actual_spend,
        "forecast_cost": forecast_cost,
        "budget_variance": budget_variance,
        "sprint_predictability": sprint_pred,
        "avg_velocity": avg_velocity,
        "avg_burndown": avg_burndown,
        "defect_leakage": defect_leakage,
        "team_health": team_health,
        "release_readiness": release_readiness,
    }
