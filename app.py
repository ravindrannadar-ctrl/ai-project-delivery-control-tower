import os
import streamlit as st
from dotenv import load_dotenv

from data.database import init_db, fetch_df, clear_all_data
from data.calculations import load_filtered_data
from ui.styles import inject_custom_css
from ui.components import render_control_tower_header
from modules.dashboard import render_dashboard
from modules.project_management import render_project_management
from modules.raid_management import render_raid_management
from modules.financial_tracking import render_financial_tracking
from modules.resource_management import render_resource_management
from modules.ai_insights import render_ai_insights
from modules.reporting import render_reporting

load_dotenv()

st.set_page_config(
    page_title="AI Project Delivery Control Tower",
    page_icon="🗼",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_db()
inject_custom_css()

# Sidebar Navigation
with st.sidebar:
    st.markdown("### 🗼 CONTROL TOWER")
    page = st.radio(
        "NAVIGATION",
        [
            "Control Tower Dashboard",
            "AI Intelligence & Advisor",
            "Project Management",
            "RAID & Governance",
            "Financial Tracking",
            "Resource & Capacity",
            "Executive Reporting",
        ],
    )
    st.markdown("---")
    if st.button("🗑️ Clear All Data", use_container_width=True):
        clear_all_data()
        st.success("All data cleared!")
        st.rerun()
    st.caption("All KPIs & charts are dynamically computed from SQLite (`control_tower.db`).")

# Global Header + Filters
ai_status = "OpenAI Connected" if os.getenv("OPENAI_API_KEY", "").strip() else "Grounded Local Engine"
all_projects = fetch_df("SELECT business_unit, programme, name FROM projects")

f1, f2, f3, f4 = st.columns(4)
with f1:
    reporting_period = st.selectbox("Reporting Period", ["Q4 2026 (Current)", "Q3 2026", "FY 2026"])
with f2:
    bu_opts = ["All"] + sorted(all_projects["business_unit"].unique().tolist())
    sel_bu = st.selectbox("Business Unit", bu_opts)
with f3:
    prog_df = all_projects if sel_bu == "All" else all_projects[all_projects["business_unit"] == sel_bu]
    prog_opts = ["All"] + sorted(prog_df["programme"].unique().tolist())
    sel_prog = st.selectbox("Programme", prog_opts)
with f4:
    proj_df = prog_df if sel_prog == "All" else prog_df[prog_df["programme"] == sel_prog]
    proj_opts = ["All"] + sorted(proj_df["name"].unique().tolist())
    sel_proj = st.selectbox("Project View", proj_opts)

render_control_tower_header(reporting_period, ai_status)

data = load_filtered_data(sel_bu, sel_prog, sel_proj)

if page == "Control Tower Dashboard":
    render_dashboard(data)
elif page == "AI Intelligence & Advisor":
    render_ai_insights(data)
elif page == "Project Management":
    render_project_management(data)
elif page == "RAID & Governance":
    render_raid_management(data)
elif page == "Financial Tracking":
    render_financial_tracking(data)
elif page == "Resource & Capacity":
    render_resource_management(data)
elif page == "Executive Reporting":
    render_reporting(data)
