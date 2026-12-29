from data.database import get_connection


def seed_demo_data() -> None:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM projects")
    if cur.fetchone()[0] > 0:
        conn.close()
        return

    projects = [
        ("PRJ-101", "Core Banking Cloud Migration", "Digital & Technology", "Cloud Transformation", "Elena Vance", "Amber", 71.0, 75.0, 62.0, "2026-01-15", "2026-11-30", 4200000, 3150000, 4650000, "Digital Innovation", 92.0, 88.0, 70.0, 78.0, 4.2, "PRJ-104", "Migrating core ledger workloads to multi-region cloud.", 1, "2026-12-28 09:00"),
        ("PRJ-102", "AI Customer Concierge & Copilot", "Customer Experience", "NextGen CX", "Marcus Sterling", "Green", 89.0, 68.0, 72.0, "2026-03-01", "2026-12-15", 1850000, 1120000, 1800000, "Customer Experience", 95.0, 94.0, 88.0, 90.0, 1.8, "", "Omnichannel GenAI assistant for tier-1 support.", 1, "2026-12-28 10:15"),
        ("PRJ-103", "ERP Finance & Supply Chain Consolidation", "Enterprise Operations", "Ops Excellence 2026", "Priya Nair", "Red", 54.0, 80.0, 56.0, "2025-11-01", "2026-10-31", 5600000, 4950000, 6450000, "Operational Excellence", 84.0, 76.0, 52.0, 65.0, 6.5, "PRJ-101", "Consolidating 4 legacy ERPs into a unified global instance.", 1, "2026-12-28 11:30"),
        ("PRJ-104", "Zero-Trust Identity & IAM Overhaul", "Cybersecurity & Risk", "Cyber Resilience", "David Chen", "Green", 91.0, 85.0, 87.0, "2026-01-10", "2026-09-30", 2100000, 1740000, 2050000, "Operational Excellence", 90.0, 97.0, 92.0, 88.0, 1.2, "", "Enterprise-wideSSO, MFA, and privileged access governance.", 1, "2026-12-27 16:40"),
        ("PRJ-105", "Automated Regulatory Reporting Hub", "Enterprise Operations", "Compliance & Risk", "Sarah Jenkins", "Amber", 74.0, 70.0, 64.0, "2026-02-15", "2026-12-20", 1450000, 1020000, 1580000, "Cost Optimisation", 81.0, 93.0, 75.0, 80.0, 3.1, "PRJ-103", "Automated Basel/IFRS data pipelines and audit trail.", 1, "2026-12-27 14:20"),
        ("PRJ-106", "Mobile Wealth App 3.0", "Customer Experience", "NextGen CX", "Liam O'Connor", "Green", 87.0, 60.0, 63.0, "2026-04-01", "2027-01-31", 2300000, 1310000, 2250000, "Customer Experience", 94.0, 91.0, 86.0, 89.0, 2.0, "PRJ-102", "Redesigned mobile wealth & advisory experience.", 1, "2026-12-27 12:00"),
        ("PRJ-107", "Data Lakehouse & Real-Time Analytics", "Digital & Technology", "Cloud Transformation", "Ananya Rao", "Green", 86.0, 78.0, 79.0, "2026-01-20", "2026-11-15", 3100000, 2290000, 3020000, "Digital Innovation", 91.0, 90.0, 84.0, 87.0, 2.4, "PRJ-101", "Unified Lakehouse for real-time telemetry and BI.", 1, "2026-12-26 17:10"),
        ("PRJ-108", "RPA Back-Office Automation Wave 2", "Enterprise Operations", "Ops Excellence 2026", "Tomoko Sato", "Green", 92.0, 90.0, 92.0, "2026-01-05", "2026-08-30", 950000, 820000, 910000, "Cost Optimisation", 88.0, 95.0, 94.0, 91.0, 1.1, "", "Automating 45 high-volume reconciliation workflows.", 1, "2026-12-26 15:00"),
        ("PRJ-109", "API Gateway & Open Banking Platform", "Digital & Technology", "Cloud Transformation", "Carlos Mendez", "Amber", 69.0, 65.0, 54.0, "2026-03-15", "2026-12-30", 2600000, 1780000, 2890000, "Digital Innovation", 89.0, 85.0, 68.0, 74.0, 4.8, "PRJ-104", "Developer portal and PSD2/Open Banking APIs.", 1, "2026-12-25 11:45"),
        ("PRJ-110", "SOC2 & Threat Intelligence Automation", "Cybersecurity & Risk", "Cyber Resilience", "David Chen", "Red", 58.0, 72.0, 49.0, "2026-02-01", "2026-10-15", 1700000, 1390000, 1980000, "Operational Excellence", 85.0, 82.0, 55.0, 69.0, 5.4, "PRJ-107", "Automated SIEM correlation and SOAR playbooks.", 1, "2026-12-25 09:30"),
    ]

    cur.executemany(
        """
        INSERT INTO projects (
            code, name, business_unit, programme, manager, rag_status, health_score,
            planned_progress, actual_progress, start_date, end_date, budget, actual_spend,
            forecast_cost, strategic_objective, strategic_alignment_score,
            governance_compliance, release_readiness, team_health, defect_leakage,
            dependencies, description, is_demo, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        projects,
    )

    milestones = [
        (1, "Landing Zone & Network Peering", "2026-04-30", "Completed", 100.0),
        (1, "Core Ledger Shadow Run", "2026-08-31", "Delayed", 65.0),
        (1, "Production Cutover Wave 1", "2026-11-15", "In Progress", 30.0),
        (2, "LLM Guardrails & RAG Pipeline", "2026-06-15", "Completed", 100.0),
        (2, "Omnichannel Beta Launch", "2026-09-30", "Completed", 100.0),
        (3, "Chart of Accounts Harmonisation", "2026-03-30", "Completed", 100.0),
        (3, "UAT Sign-off & Data Migration", "2026-08-15", "Delayed", 45.0),
        (4, "SSO & MFA Rollout", "2026-05-30", "Completed", 100.0),
        (4, "PAM Vault Integration", "2026-09-15", "Completed", 100.0),
        (5, "Data Lineage Mapping", "2026-06-30", "Completed", 100.0),
        (5, "Automated Submission Dry Run", "2026-10-30", "In Progress", 60.0),
        (6, "iOS/Android Design System", "2026-07-15", "Completed", 100.0),
        (7, "Bronze/Silver Ingestion Pipelines", "2026-06-01", "Completed", 100.0),
        (8, "Bot Factory Go-Live", "2026-05-15", "Completed", 100.0),
        (9, "OAuth2 & Rate Limiting", "2026-08-01", "Delayed", 55.0),
        (10, "SOAR Playbook Integration", "2026-07-30", "Delayed", 40.0),
    ]
    cur.executemany(
        "INSERT INTO milestones (project_id, name, due_date, status, completion_pct) VALUES (?, ?, ?, ?, ?)",
        milestones,
    )

    raid_items = [
        (3, "Risk", "Legacy ERP Data Quality & Reconciliation Gaps", "45% of historical vendor records have schema mismatches.", 5, 5, "Critical", "Open", "Priya Nair", "Deploy automated cleansing scripts & dedicated data stewards.", "2026-09-15", "2026-12-01 10:00"),
        (1, "Risk", "Cloud Egress & Latency Spike on Core Ledger", "Cross-region replication latency exceeding 35ms SLA.", 4, 5, "Critical", "Open", "Elena Vance", "Provision dedicated Direct Connect & tune batching.", "2026-09-30", "2026-12-03 11:00"),
        (10, "Issue", "SIEM Vendor Connector Memory Leak", "Production log ingestion drops under peak load.", 4, 4, "Critical", "Open", "David Chen", "Vendor hotfix scheduled; temporary rate-limit applied.", "2026-09-10", "2026-12-05 09:30"),
        (9, "Dependency", "IAM OAuth2 Token Service Dependency", "API Gateway blocked waiting on PRJ-104 token endpoint.", 3, 4, "High", "Open", "Carlos Mendez", "Joint sprint with IAM team to expose staging endpoint.", "2026-09-20", "2026-12-06 14:00"),
        (5, "Risk", "Regulatory Schema Change by Central Bank", "New reporting fields announced for Q4.", 3, 4, "High", "Open", "Sarah Jenkins", "Buffer 2 sprints for schema extension.", "2026-10-05", "2026-12-08 16:00"),
        (3, "Issue", "SAP/Oracle Specialist Attrition", "2 lead architects resigned during UAT phase.", 4, 4, "Critical", "Open", "Priya Nair", "Onboarded 2 external principal consultants.", "2026-09-12", "2026-12-10 08:45"),
        (2, "Risk", "LLM Hallucination in Complex Fee Queries", "Edge-case prompts bypass standard RAG context.", 2, 4, "Medium", "Open", "Marcus Sterling", "Strict citation grounding + confidence threshold.", "2026-10-01", "2026-12-12 13:20"),
        (6, "Assumption", "App Store Review SLA <= 48 Hours", "Assumes fast-track enterprise review.", 2, 3, "Medium", "Open", "Liam O'Connor", "Submit release candidate 10 days early.", "2026-11-01", "2026-12-14 10:15"),
        (7, "Risk", "Snowflake Compute Cost Overrun", "Unbounded ad-hoc queries increasing monthly burn.", 3, 3, "Medium", "Mitigated", "Ananya Rao", "Auto-suspend warehouses & resource monitors enabled.", "2026-09-01", "2026-12-15 15:00"),
        (4, "Issue", "Legacy App SAML Compatibility", "3 internal apps lack SAML 2.0 support.", 2, 3, "Medium", "Closed", "David Chen", "Wrapped behind reverse proxy.", "2026-08-20", "2026-12-16 11:00"),
    ]
    cur.executemany(
        """
        INSERT INTO raid_items (
            project_id, item_type, title, description, probability, impact,
            severity, status, owner, mitigation, due_date, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        raid_items,
    )

    resources = [
        ("Cloud & Platform Engineering", "Digital & Technology", 1600, 1520, 1780, "Kubernetes / FinOps", "High"),
        ("Data & AI Engineering", "Digital & Technology", 1200, 1140, 1320, "LLM Ops / Spark", "High"),
        ("ERP & Finance Systems", "Enterprise Operations", 1400, 1380, 1650, "SAP S/4HANA", "Critical"),
        ("Cybersecurity & IAM", "Cybersecurity & Risk", 960, 890, 1020, "SOAR / Zero-Trust", "Medium"),
        ("Mobile & Frontend", "Customer Experience", 1100, 920, 950, "None", "Low"),
        ("QA & Release Automation", "Digital & Technology", 800, 760, 890, "Performance Testing", "Medium"),
    ]
    cur.executemany(
        """
        INSERT INTO resources (
            team_name, business_unit, total_capacity_hrs, allocated_hrs,
            demand_hrs, skill_gap, bottleneck_level
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        resources,
    )

    sprints = [
        (1, "Sprint 14", 55, 48, 87.3, 12),
        (1, "Sprint 15", 60, 50, 83.3, 15),
        (2, "Sprint 14", 45, 44, 97.8, 3),
        (2, "Sprint 15", 48, 47, 97.9, 2),
        (3, "Sprint 14", 65, 42, 64.6, 28),
        (3, "Sprint 15", 65, 40, 61.5, 32),
        (4, "Sprint 14", 40, 39, 97.5, 2),
        (6, "Sprint 14", 50, 48, 96.0, 4),
        (7, "Sprint 14", 52, 49, 94.2, 5),
        (9, "Sprint 14", 48, 36, 75.0, 16),
    ]
    cur.executemany(
        """
        INSERT INTO sprints (
            project_id, sprint_name, planned_points, completed_points,
            predictability_pct, burndown_remaining
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        sprints,
    )

    activities = [
        ("2026-12-28 11:30", "Priya Nair", "Escalated", "PRJ-103 ERP Consolidation", "RAG changed to Red due to UAT data quality"),
        ("2026-12-28 10:15", "Marcus Sterling", "Completed Milestone", "PRJ-102 AI Concierge", "Omnichannel Beta Launch signed off"),
        ("2026-12-28 09:00", "Elena Vance", "Updated Forecast", "PRJ-101 Core Banking", "FAC revised to $4.65M (+10.7%)"),
        ("2026-12-27 16:40", "David Chen", "Closed Issue", "PRJ-104 Zero-Trust IAM", "Legacy SAML proxy deployed"),
        ("2026-12-27 14:20", "AI Engine", "Risk Alert", "PRJ-110 SOC2 Automation", "Detected velocity drop & SIEM connector bottleneck"),
    ]
    cur.executemany(
        "INSERT INTO activity_log (timestamp, actor, action, entity, details) VALUES (?, ?, ?, ?, ?)",
        activities,
    )

    conn.commit()
    conn.close()
