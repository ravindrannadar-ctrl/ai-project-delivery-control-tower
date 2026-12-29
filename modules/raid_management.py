import streamlit as st
from datetime import date
from data.database import add_raid_item, update_raid_status
from ui.components import render_section_header
from ui.charts import risk_heatmap_chart


def render_raid_management(data: dict) -> None:
    render_section_header("RAID & Governance Management", "RISKS • ASSUMPTIONS • ISSUES • DEPENDENCIES")
    df = data["projects"]
    raid = data["raid"]

    c_chart, c_form = st.columns([1.2, 1.0])
    with c_chart:
        st.plotly_chart(risk_heatmap_chart(raid), use_container_width=True)

    with c_form:
        st.markdown('<div class="glass-card"><div class="kpi-label">LOG NEW RAID ITEM</div>', unsafe_allow_html=True)
        if not df.empty:
            with st.form("add_raid_form"):
                proj_map = dict(zip(df["name"], df["id"]))
                sel_p = st.selectbox("Project", list(proj_map.keys()))
                r_type = st.selectbox("Type", ["Risk", "Issue", "Dependency", "Assumption"])
                title = st.text_input("Title")
                p_col, i_col = st.columns(2)
                prob = p_col.slider("Probability (1-5)", 1, 5, 3)
                imp = i_col.slider("Impact (1-5)", 1, 5, 4)
                owner = st.text_input("Owner", value="Elena Vance")
                mitigation = st.text_input("Mitigation / Action Plan")
                due = st.date_input("Target Date", value=date(2026, 10, 30))
                if st.form_submit_button("Add RAID Item", type="primary"):
                    if title.strip():
                        add_raid_item({
                            "project_id": proj_map[sel_p], "item_type": r_type,
                            "title": title.strip(), "probability": prob, "impact": imp,
                            "owner": owner.strip(), "mitigation": mitigation.strip(), "due_date": str(due),
                        })
                        st.success("RAID item logged!")
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.subheader("RAID Register (Update or Close Items)")
    if raid.empty:
        st.info("No RAID items in current filter.")
    else:
        st.dataframe(
            raid[["id", "item_type", "title", "severity", "probability", "impact", "status", "owner", "mitigation"]],
            use_container_width=True,
            hide_index=True,
        )
        with st.form("update_raid_form"):
            u1, u2, u3 = st.columns([1, 1, 2])
            raid_id = u1.selectbox("Select RAID ID", raid["id"].tolist())
            new_status = u2.selectbox("New Status", ["Open", "Mitigated", "Closed"])
            new_mit = u3.text_input("Updated Mitigation (optional)")
            if st.form_submit_button("Update RAID Status"):
                update_raid_status(int(raid_id), new_status, new_mit if new_mit.strip() else None)
                st.success(f"RAID #{raid_id} updated to {new_status}!")
                st.rerun()
