import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Any, Optional
import pandas as pd

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "control_tower.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            business_unit TEXT NOT NULL,
            programme TEXT NOT NULL,
            manager TEXT NOT NULL,
            rag_status TEXT NOT NULL DEFAULT 'Green',
            health_score REAL NOT NULL DEFAULT 85.0,
            planned_progress REAL NOT NULL DEFAULT 50.0,
            actual_progress REAL NOT NULL DEFAULT 50.0,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            budget REAL NOT NULL DEFAULT 0.0,
            actual_spend REAL NOT NULL DEFAULT 0.0,
            forecast_cost REAL NOT NULL DEFAULT 0.0,
            strategic_objective TEXT NOT NULL,
            strategic_alignment_score REAL NOT NULL DEFAULT 80.0,
            governance_compliance REAL NOT NULL DEFAULT 90.0,
            release_readiness REAL NOT NULL DEFAULT 80.0,
            team_health REAL NOT NULL DEFAULT 82.0,
            defect_leakage REAL NOT NULL DEFAULT 3.5,
            dependencies TEXT DEFAULT '',
            description TEXT DEFAULT '',
            is_demo INTEGER NOT NULL DEFAULT 1,
            updated_at TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS milestones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            due_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'In Progress',
            completion_pct REAL NOT NULL DEFAULT 0.0,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS raid_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            item_type TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            probability INTEGER NOT NULL DEFAULT 3,
            impact INTEGER NOT NULL DEFAULT 3,
            severity TEXT NOT NULL DEFAULT 'Medium',
            status TEXT NOT NULL DEFAULT 'Open',
            owner TEXT NOT NULL,
            mitigation TEXT DEFAULT '',
            due_date TEXT DEFAULT '',
            created_at TEXT NOT NULL,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS resources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_name TEXT NOT NULL,
            business_unit TEXT NOT NULL,
            total_capacity_hrs REAL NOT NULL,
            allocated_hrs REAL NOT NULL,
            demand_hrs REAL NOT NULL,
            skill_gap TEXT DEFAULT 'None',
            bottleneck_level TEXT DEFAULT 'Low'
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS sprints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            sprint_name TEXT NOT NULL,
            planned_points INTEGER NOT NULL,
            completed_points INTEGER NOT NULL,
            predictability_pct REAL NOT NULL,
            burndown_remaining INTEGER NOT NULL,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS activity_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            actor TEXT NOT NULL,
            action TEXT NOT NULL,
            entity TEXT NOT NULL,
            details TEXT DEFAULT ''
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS uploaded_documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            doc_type TEXT NOT NULL,
            uploaded_at TEXT NOT NULL,
            summary TEXT DEFAULT '',
            raw_excerpt TEXT DEFAULT ''
        )
    """)

    conn.commit()
    conn.close()


def log_activity(actor: str, action: str, entity: str, details: str = "") -> None:
    conn = get_connection()
    conn.execute(
        "INSERT INTO activity_log (timestamp, actor, action, entity, details) VALUES (?, ?, ?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M"), actor, action, entity, details),
    )
    conn.commit()
    conn.close()


def fetch_df(query: str, params: tuple = ()) -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df


def create_project(data: Dict[str, Any]) -> int:
    conn = get_connection()
    cur = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    cur.execute(
        """
        INSERT INTO projects (
            code, name, business_unit, programme, manager, rag_status, health_score,
            planned_progress, actual_progress, start_date, end_date, budget, actual_spend,
            forecast_cost, strategic_objective, strategic_alignment_score,
            governance_compliance, release_readiness, team_health, defect_leakage,
            dependencies, description, is_demo, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["code"], data["name"], data["business_unit"], data["programme"],
            data["manager"], data["rag_status"], data["health_score"],
            data["planned_progress"], data["actual_progress"], data["start_date"],
            data["end_date"], data["budget"], data["actual_spend"], data["forecast_cost"],
            data["strategic_objective"], data["strategic_alignment_score"],
            data.get("governance_compliance", 90.0), data.get("release_readiness", 80.0),
            data.get("team_health", 82.0), data.get("defect_leakage", 3.0),
            data.get("dependencies", ""), data.get("description", ""),
            data.get("is_demo", 0), now
        ),
    )
    pid = cur.lastrowid
    conn.commit()
    conn.close()
    log_activity(data["manager"], "Created Project", f"{data['code']} - {data['name']}", f"RAG: {data['rag_status']}")
    return pid


def update_project(project_id: int, data: Dict[str, Any]) -> None:
    conn = get_connection()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.execute(
        """
        UPDATE projects SET
            name=?, business_unit=?, programme=?, manager=?, rag_status=?,
            health_score=?, planned_progress=?, actual_progress=?, start_date=?,
            end_date=?, budget=?, actual_spend=?, forecast_cost=?,
            strategic_objective=?, strategic_alignment_score=?,
            governance_compliance=?, release_readiness=?, team_health=?,
            defect_leakage=?, dependencies=?, description=?, updated_at=?
        WHERE id=?
        """,
        (
            data["name"], data["business_unit"], data["programme"], data["manager"],
            data["rag_status"], data["health_score"], data["planned_progress"],
            data["actual_progress"], data["start_date"], data["end_date"],
            data["budget"], data["actual_spend"], data["forecast_cost"],
            data["strategic_objective"], data["strategic_alignment_score"],
            data.get("governance_compliance", 90.0), data.get("release_readiness", 80.0),
            data.get("team_health", 82.0), data.get("defect_leakage", 3.0),
            data.get("dependencies", ""), data.get("description", ""), now, project_id
        ),
    )
    conn.commit()
    conn.close()
    log_activity(data["manager"], "Updated Project", data["name"], f"Progress: {data['actual_progress']}% | RAG: {data['rag_status']}")


def add_milestone(project_id: int, name: str, due_date: str, status: str, completion_pct: float) -> None:
    conn = get_connection()
    conn.execute(
        "INSERT INTO milestones (project_id, name, due_date, status, completion_pct) VALUES (?, ?, ?, ?, ?)",
        (project_id, name, due_date, status, completion_pct),
    )
    conn.commit()
    conn.close()
    log_activity("PMO User", "Added Milestone", name, f"Due: {due_date} ({status})")


def add_raid_item(data: Dict[str, Any]) -> None:
    conn = get_connection()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    score = data["probability"] * data["impact"]
    severity = "Critical" if score >= 16 else "High" if score >= 10 else "Medium" if score >= 5 else "Low"
    conn.execute(
        """
        INSERT INTO raid_items (
            project_id, item_type, title, description, probability, impact,
            severity, status, owner, mitigation, due_date, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["project_id"], data["item_type"], data["title"], data.get("description", ""),
            data["probability"], data["impact"], severity, data.get("status", "Open"),
            data["owner"], data.get("mitigation", ""), data.get("due_date", ""), now
        ),
    )
    conn.commit()
    conn.close()
    log_activity(data["owner"], f"Logged {data['item_type']}", data["title"], f"Severity: {severity}")


def update_raid_status(raid_id: int, status: str, mitigation: Optional[str] = None) -> None:
    conn = get_connection()
    if mitigation is not None:
        conn.execute("UPDATE raid_items SET status=?, mitigation=? WHERE id=?", (status, mitigation, raid_id))
    else:
        conn.execute("UPDATE raid_items SET status=? WHERE id=?", (status, raid_id))
    conn.commit()
    conn.close()
    log_activity("PMO User", "Updated RAID", f"Item #{raid_id}", f"Status -> {status}")


def save_uploaded_doc(filename: str, doc_type: str, summary: str, raw_excerpt: str) -> None:
    conn = get_connection()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.execute(
        "INSERT INTO uploaded_documents (filename, doc_type, uploaded_at, summary, raw_excerpt) VALUES (?, ?, ?, ?, ?)",
        (filename, doc_type, now, summary, raw_excerpt[:4000]),
    )
    conn.commit()
    conn.close()
    log_activity("AI Engine", "Analysed Document", filename, f"Type: {doc_type}")


def clear_all_data() -> None:
    conn = get_connection()
    for table in ["milestones", "raid_items", "sprints", "projects", "resources", "activity_log", "uploaded_documents"]:
        conn.execute(f"DELETE FROM {table}")
    conn.commit()
    conn.close()


def import_projects_from_df(df_up: pd.DataFrame) -> int:
    count = 0
    conn = get_connection()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    for idx, row in df_up.iterrows():
        code = str(row.get("Project Code", f"PRJ-{100 + idx}")).strip()
        name = str(row.get("Project Name", f"Project {idx + 1}")).strip()
        rag = str(row.get("RAG Status", "Green")).strip()
        if rag not in ("Green", "Amber", "Red"):
            rag = "Green"
        health = 88.0 if rag == "Green" else 70.0 if rag == "Amber" else 52.0
        conn.execute(
            """
            INSERT INTO projects (
                code, name, business_unit, programme, manager, rag_status, health_score,
                planned_progress, actual_progress, start_date, end_date, budget, actual_spend,
                forecast_cost, strategic_objective, strategic_alignment_score,
                governance_compliance, release_readiness, team_health, defect_leakage,
                dependencies, description, is_demo, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(code) DO UPDATE SET
                name=excluded.name, business_unit=excluded.business_unit, programme=excluded.programme,
                manager=excluded.manager, rag_status=excluded.rag_status, health_score=excluded.health_score,
                planned_progress=excluded.planned_progress, actual_progress=excluded.actual_progress,
                start_date=excluded.start_date, end_date=excluded.end_date, budget=excluded.budget,
                actual_spend=excluded.actual_spend, forecast_cost=excluded.forecast_cost,
                strategic_objective=excluded.strategic_objective, description=excluded.description,
                updated_at=excluded.updated_at
            """,
            (
                code, name, str(row.get("Business Unit", "General")), str(row.get("Programme", "Core")),
                str(row.get("Project Manager", "Unassigned")), rag, health,
                float(row.get("Planned Progress %", 50.0)), float(row.get("Actual Progress %", 50.0)),
                str(row.get("Start Date", "2026-01-01")), str(row.get("End Date", "2026-12-31")),
                float(row.get("Approved Budget", 0.0)), float(row.get("Actual Spend", 0.0)),
                float(row.get("Forecast at Completion", 0.0)),
                str(row.get("Strategic Objective", "Operational Excellence")), 85.0,
                90.0, 80.0, 82.0, 3.0, "", str(row.get("Top Risk or Blocker", "")), 0, now
            ),
        )
        count += 1
    conn.commit()
    conn.close()
    log_activity("User Upload", "Imported Projects", f"{count} projects", "Via CSV/Excel Tracker")
    return count
