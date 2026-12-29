# AI Project Delivery Control Tower

**Driving Strategic Delivery | Predicting Risks | Enabling Decisions**

An enterprise-grade, dark-mode glassmorphism PMO & Portfolio Control Tower built with Python, Streamlit, Plotly, Pandas, and SQLite.

## Project Structure
```text
ai-project-delivery-control-tower/
├── app.py                     # Main entry point, global filters & navigation
├── requirements.txt           # Python dependencies
├── .streamlit/config.toml       # Dark theme configuration
├── data/
│   ├── database.py            # SQLite schema & CRUD persistence
│   ├── seed_data.py           # Realistic DEMO DATA across BUs, Programmes, Projects
│   └── calculations.py        # Dynamic KPI, variance & health calculations
├── ui/
│   ├── styles.py              # Custom glassmorphism CSS & neon accents
│   ├── components.py          # Reusable KPI cards, headers & badges
│   └── charts.py              # Dark-mode Plotly interactive charts
├── modules/
│   ├── dashboard.py           # 7-Row Control Tower Dashboard + Intelligence Feed
│   ├── project_management.py  # Create/Edit projects, milestones & drill-down
│   ├── raid_management.py     # Interactive RAID log & risk heatmap
│   ├── financial_tracking.py  # Budget, Actuals, FAC & variance
│   ├── resource_management.py # Capacity vs Demand & bottlenecks
│   ├── ai_insights.py         # Document Upload Analyzer & AI Executive Advisor
│   └── reporting.py           # SteerCo Executive Report & CSV export
└── assets/architecture.md     # System architecture diagram
```

## Local Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. (Optional) Set `OPENAI_API_KEY` in a `.env` file to enable LLM-powered Executive Advisor responses (falls back to the grounded local analytical engine automatically if unset).
3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Deploying to Streamlit Community Cloud
1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select your repository, branch, and set **Main file path** to `app.py`.
4. (Optional) Add `OPENAI_API_KEY` in **Advanced settings -> Secrets**.
5. Click **Deploy**.
