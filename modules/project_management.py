import streamlit as st
from datetime import date
from data.database import create_project, update_project, add_milestone
from ui.components import render_section_header, render_kpi_card


def render_project_management(data: dict) -> None:
    render_section_header("Project Management & Drill-Down", "CREATE • EDIT • MILESTONES")
    df = data["projects"]
    ms = data["milestones"]

    tab1, tab2, tab3 = st.tabs(["Project Drill-Down", "Create New Project", "Edit Project & Milestones"])

    with tab1:
        if df.empty:
            st.warning("No projects match the current filter.")
        else:
            sel_name = st.selectbox("Select Project for Drill-Down", df["name"].tolist())
            proj = df[df["name"] == sel_name].iloc[0]
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                render_kpi_card("RAG & Health", f"{proj['rag_status']} ({proj['health_score']}%)", f"PM: {proj['manager']}", "#00f0ff")
            with c2:
                render_kpi_card("Progress", f"{proj['actual_progress']}%", f"Planned: {proj['planned_progress']}%", "#a855f7")
            with c3:
                render_kpi_card("Budget vs FAC", f"${proj['budget']/1e6:.2f}M", f"FAC: ${proj['forecast_cost']/1e6:.2f}M", "#f59e0b")
            with c4:
                render_kpi_card("Release Readiness", f"{proj['release_readiness']}%", f"Gov: {proj['governance_compliance']}%", "#10b981")

            st.markdown(f"**Programme:** {proj['programme']} | **Business Unit:** {proj['business_unit']} | **Dependencies:** {proj['dependencies'] or 'None'}")
            st.markdown(f"**Description:** {proj['description']}")

            proj_ms = ms[ms["project_id"] == proj["id"]]
            st.subheader("Project Milestones")
            if proj_ms.empty:
                st.info("No milestones recorded for this project.")
            else:
                st.dataframe(proj_ms[["name", "due_date", "status", "completion_pct"]], use_container_width=True, hide_index=True)

    with tab2:
        with st.form("create_project_form"):
            c1, c2 = st.columns(2)
            with c1:
                code = st.text_input("Project Code", value="PRJ-111")
                name = st.text_input("Project Name", placeholder="e.g., NextGen Payment Hub")
                bu = st.selectbox("Business Unit", ["Digital & Technology", "Customer Experience", "Enterprise Operations", "Cybersecurity & Risk"])
                prog = st.text_input("Programme", value="Cloud Transformation")
                mgr = st.text_input("Project Manager", value="Alex Morgan")
                rag = st.selectbox("RAG Status", ["Green", "Amber", "Red"])
            with c2:
                start_d = st.date_input("Start Date", value=date(2026, 5, 1))
                end_d = st.date_input("End Date", value=date(2026, 12, 31))
                budget = st.number_input("Approved Budget ($)", min_value=50000, value=1200000, step=50000)
                actual_s = st.number_input("Actual Spend ($)", min_value=0, value=250000, step=25000)
                fac = st.number_input("Forecast at Completion ($)", min_value=50000, value=1200000, step=50000)
                obj = st.selectbox("Strategic Objective", ["Digital Innovation", "Customer Experience", "Operational Excellence", "Cost Optimisation"])
            deps = st.text_input("Dependencies (comma-separated project codes)")
            desc = st.text_area("Project Description")

            if st.form_submit_button("Create Project", type="primary"):
                if not name.strip():
                    st.error("Project Name is required.")
                else:
                    health = 88.0 if rag == "Green" else 70.0 if rag == "Amber" else 52.0
                    create_project({
                        "code": code.strip(), "name": name.strip(), "business_unit": bu,
                        "programme": prog.strip(), "manager": mgr.strip(), "rag_status": rag,
                        "health_score": health, "planned_progress": 30.0, "actual_progress": 30.0,
                        "start_date": str(start_d), "end_date": str(end_d),
                        "budget": float(budget), "actual_spend": float(actual_s), "forecast_cost": float(fac),
                        "strategic_objective": obj, "strategic_alignment_score": 88.0,
                        "dependencies": deps, "description": desc, "is_demo": 0,
                    })
                    st.success(f"Project **{code} - {name}** created and persisted!")
                    st.rerun()

    with tab3:
        if df.empty:
            st.info("No projects available to edit.")
        else:
            edit_name = st.selectbox("Select Project to Edit", df["name"].tolist(), key="edit_proj_sel")
            ep = df[df["name"] == edit_name].iloc[0]
            with st.form("edit_project_form"):
                c1, c2 = st.columns(2)
                with c1:
                    new_mgr = st.text_input("Project Manager", value=ep["manager"])
                    new_rag = st.selectbox("RAG Status", ["Green", "Amber", "Red"], index=["Green", "Amber", "Red"].index(ep["rag_status"]))
                    new_health = st.slider("Health Score (%)", 0.0, 100.0, float(ep["health_score"]))
                    new_act_p = st.slider("Actual Progress (%)", 0.0, 100.0, float(ep["actual_progress"]))
                with c2:
                    new_plan_p = st.slider("Planned Progress (%)", 0.0, 100.0, float(ep["planned_progress"]))
                    new_spend = st.number_input("Actual Spend ($)", value=float(ep["actual_spend"]), step=25000.0)
                    new_fac = st.number_input("Forecast Cost ($)", value=float(ep["forecast_cost"]), step=25000.0)
                    new_deps = st.text_input("Dependencies", value=ep["dependencies"] or "")
                if st.form_submit_button("Save Project Updates", type="primary"):
                    update_project(int(ep["id"]), {
                        "name": ep["name"], "business_unit": ep["business_unit"], "programme": ep["programme"],
                        "manager": new_mgr, "rag_status": new_rag, "health_score": new_health,
                        "planned_progress": new_plan_p, "actual_progress": new_act_p,
                        "start_date": ep["start_date"], "end_date": ep["end_date"],
                        "budget": float(ep["budget"]), "actual_spend": new_spend, "forecast_cost": new_fac,
                        "strategic_objective": ep["strategic_objective"],
                        "strategic_alignment_score": float(ep["strategic_alignment_score"]),
                        "dependencies": new_deps, "description": ep["description"],
                    })
                    st.success("Project updated!")
                    st.rerun()

            st.subheader("Add Milestone")
            with st.form("add_ms_form"):
                m1, m2, m3 = st.columns(3)
                ms_name = m1.text_input("Milestone Name")
                ms_due = m2.date_input("Due Date", value=date(2026, 11, 30))
                ms_status = m3.selectbox("Status", ["In Progress", "Completed", "Delayed"])
                if st.form_submit_button("Add Milestone"):
                    if ms_name.strip():
                        add_milestone(int(ep["id"]), ms_name.strip(), str(ms_due), ms_status, 100.0 if ms_status == "Completed" else 50.0)
                        st.success("Milestone added!")
                        st.rerun()
