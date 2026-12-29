# Architecture Diagram — AI Project Delivery Control Tower

```mermaid
flowchart TD
    User["Executive / PMO User"] --> UI["Streamlit App (app.py)"]
    UI --> Styles["Custom Glassmorphism CSS & Components (ui/)"]
    UI --> Modules["Modular Feature Pages (modules/)"]
    Modules --> Dash["Control Tower Dashboard"]
    Modules --> PM["Project Management & Drill-Down"]
    Modules --> RAID["RAID & Governance"]
    Modules --> Fin["Financial Tracking"]
    Modules --> Res["Resource & Capacity"]
    Modules --> AI["AI Intelligence Engine & Advisor"]
    Modules --> Rep["Executive Reporting"]

    AI --> OpenAI["OpenAI API (Optional via OPENAI_API_KEY)"]
    AI --> LocalAI["Grounded Local Analytical Engine"]
    Modules --> Calc["Dynamic KPI & Variance Engine (data/calculations.py)"]
    Calc --> DB["SQLite Persistence (control_tower.db)"]
    Seed["Demo Data Seeder (data/seed_data.py)"] --> DB
```
