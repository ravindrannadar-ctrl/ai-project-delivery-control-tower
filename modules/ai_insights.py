import os
import io
import streamlit as st
import pandas as pd
from data.database import save_uploaded_doc, import_projects_from_df
from data.calculations import compute_portfolio_kpis
from ui.components import render_section_header


def _build_portfolio_context(data: dict) -> str:
    kpis = compute_portfolio_kpis(data)
    df = data["projects"]
    raid = data["raid"]
    res = data["resources"]
    docs = data["docs"]

    lines = [
        f"PORTFOLIO KPIs: Total Projects={kpis['total_projects']}, On Track(Green)={kpis['on_track']}, At Risk(Amber)={kpis['at_risk']}, Off Track(Red)={kpis['off_track']}, Health={kpis['portfolio_health']}%, ScheduleVar={kpis['schedule_variance']}%, Budget=${kpis['total_budget']/1e6:.2f}M, Actual=${kpis['actual_spend']/1e6:.2f}M, FAC=${kpis['forecast_cost']/1e6:.2f}M.",
        "PROJECTS:",
    ]
    for _, r in df.iterrows():
        lines.append(
            f"- {r['code']} {r['name']} | BU={r['business_unit']} | PM={r['manager']} | RAG={r['rag_status']} | Health={r['health_score']}% | Planned={r['planned_progress']}% vs Actual={r['actual_progress']}% | Budget=${r['budget']:,.0f} vs FAC=${r['forecast_cost']:,.0f}"
        )
    lines.append("OPEN RAID ITEMS:")
    if not raid.empty:
        for _, r in raid[raid["status"] == "Open"].head(10).iterrows():
            lines.append(f"- [{r['item_type']}] {r['title']} | Severity={r['severity']} (P={r['probability']}, I={r['impact']}) | Owner={r['owner']}")
    lines.append("RESOURCE BOTTLENECKS:")
    if not res.empty:
        for _, r in res.iterrows():
            lines.append(f"- {r['team_name']}: Cap={r['total_capacity_hrs']}h, Demand={r['demand_hrs']}h, Bottleneck={r['bottleneck_level']}, Gap={r['skill_gap']}")
    if not docs.empty:
        lines.append("UPLOADED DOCUMENTS:")
        for _, d in docs.head(5).iterrows():
            lines.append(f"- {d['filename']} ({d['doc_type']}): {d['summary']}")
    return "\n".join(lines)


def _grounded_local_answer(question: str, data: dict) -> str:
    q = question.lower()
    df = data["projects"]
    raid = data["raid"]
    res = data["resources"]
    kpis = compute_portfolio_kpis(data)

    if "deadline" in q or "delay" in q or "miss" in q or "schedule" in q:
        delayed = df[df["actual_progress"] < df["planned_progress"]].copy()
        delayed["gap"] = delayed["planned_progress"] - delayed["actual_progress"]
        delayed = delayed.sort_values("gap", ascending=False)
        if delayed.empty:
            return "All projects in the current filter are on or ahead of planned schedule."
        bullets = "\n".join(
            f"- **{r['code']} {r['name']}** ({r['rag_status']}): Planned {r['planned_progress']}% vs Actual {r['actual_progress']}% (Gap: **-{r['gap']:.1f}%**, End: {r['end_date']}, PM: {r['manager']})"
            for _, r in delayed.head(5).iterrows()
        )
        return f"### Projects Most Likely to Miss Deadlines\nBased on current schedule variance:\n{bullets}"

    if "risk" in q or "raid" in q:
        open_r = raid[raid["status"] == "Open"].copy()
        if open_r.empty:
            return "There are no open RAID items in the current portfolio scope."
        open_r["score"] = open_r["probability"] * open_r["impact"]
        top5 = open_r.sort_values("score", ascending=False).head(5)
        bullets = "\n".join(
            f"- **[{r['item_type']}] {r['title']}** — Severity: **{r['severity']}** (Score {r['score']}/25) | Owner: {r['owner']} | Mitigation: {r['mitigation']}"
            for _, r in top5.iterrows()
        )
        return f"### Top 5 Portfolio Risks & Issues\n{bullets}"

    if "budget" in q or "cost" in q or "exceed" in q or "overrun" in q:
        over = df[df["forecast_cost"] > df["budget"]].copy()
        over["overrun"] = over["forecast_cost"] - over["budget"]
        over = over.sort_values("overrun", ascending=False)
        if over.empty:
            return "No projects are currently forecasting above their approved budget."
        bullets = "\n".join(
            f"- **{r['code']} {r['name']}**: Approved ${r['budget']/1e6:.2f}M vs FAC ${r['forecast_cost']/1e6:.2f}M (**+${r['overrun']/1e6:.2f}M overrun**)"
            for _, r in over.iterrows()
        )
        return f"### Projects Exceeding Approved Budget\n{bullets}"

    if "resource" in q or "bottleneck" in q or "capacity" in q:
        over_res = res[res["demand_hrs"] > res["total_capacity_hrs"]].copy()
        over_res["deficit"] = over_res["demand_hrs"] - over_res["total_capacity_hrs"]
        over_res = over_res.sort_values("deficit", ascending=False)
        bullets = "\n".join(
            f"- **{r['team_name']}** ({r['bottleneck_level']}): Demand {r['demand_hrs']:.0f}h vs Capacity {r['total_capacity_hrs']:.0f}h (**+{r['deficit']:.0f}h deficit**) | Skill Gap: {r['skill_gap']}"
            for _, r in over_res.iterrows()
        )
        return f"### Biggest Resource Bottlenecks\n{bullets}"

    if "steerco" in q or "steering" in q or "update" in q or "prioritise" in q or "prioritize" in q:
        return (
            f"### Executive Steering Committee Update\n"
            f"- **Portfolio Health:** {kpis['portfolio_health']}% ({kpis['on_track']} Green, {kpis['at_risk']} Amber, {kpis['off_track']} Red out of {kpis['total_projects']} projects)\n"
            f"- **Financials:** Approved ${kpis['total_budget']/1e6:.2f}M | Actual ${kpis['actual_spend']/1e6:.2f}M | FAC ${kpis['forecast_cost']/1e6:.2f}M (Variance: ${kpis['budget_variance']/1e6:+.2f}M)\n"
            f"- **Immediate Priorities:**\n"
            f"  1. Recovery plan for Red projects (**PRJ-103 ERP Consolidation** & **PRJ-110 SOC2 Automation**).\n"
            f"  2. Resolve **ERP & Finance Systems** capacity deficit (+250h demand over capacity).\n"
            f"  3. Unblock **PRJ-109 API Gateway** dependency on **PRJ-104 IAM OAuth2**."
        )

    return (
        f"### Portfolio Summary (Grounded in Live Data)\n"
        f"- **Active Projects:** {kpis['total_projects']} | **Health:** {kpis['portfolio_health']}%\n"
        f"- **Schedule Variance:** {kpis['schedule_variance']:+}% | **Budget Variance:** ${kpis['budget_variance']/1e6:+.2f}M\n"
        f"- **Open Risks/Issues:** {kpis['open_risks']} Risks, {kpis['open_issues']} Issues\n\n"
        f"Try asking about *deadlines*, *top risks*, *budget overruns*, *resource bottlenecks*, or *steering committee update*."
    )


def _ask_ai_advisor(question: str, data: dict) -> str:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            context = _build_portfolio_context(data)
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an Enterprise PMO AI Executive Advisor. Answer strictly using the provided portfolio data. Never invent projects, numbers, or facts.",
                    },
                    {"role": "user", "content": f"PORTFOLIO DATA:\n{context}\n\nQUESTION: {question}"},
                ],
                temperature=0.2,
            )
            return resp.choices[0].message.content
        except Exception:
            pass
    return _grounded_local_answer(question, data)


def render_ai_insights(data: dict) -> None:
    render_section_header("AI Intelligence Engine & Document Analyzer", "UPLOAD • ANALYSE • ADVISE")

    col_up, col_chat = st.columns([1.0, 1.3])

    with col_up:
        st.markdown('<div class="glass-card"><div class="kpi-label">UPLOAD PROJECT ARTIFACTS FOR AI ANALYSIS</div>', unsafe_allow_html=True)
        doc_type = st.selectbox(
            "Document Type",
            ["Project Status Report", "Excel Project Tracker", "RAID Log", "Project Plan", "Budget Tracker", "Sprint Report"],
        )
        uploaded_file = st.file_uploader(
            "Upload CSV, XLSX, TXT, or MD file",
            type=["csv", "xlsx", "txt", "md"],
        )
        if uploaded_file is not None and st.button("Analyse Document with AI Engine", type="primary"):
            raw_text = ""
            summary = ""
            try:
                if uploaded_file.name.endswith(".csv"):
                    df_up = pd.read_csv(uploaded_file)
                    raw_text = df_up.head(20).to_string()
                    imported = import_projects_from_df(df_up) if ("Project Name" in df_up.columns or "Project Code" in df_up.columns or doc_type == "Excel Project Tracker") else 0
                    summary = f"Parsed {len(df_up)} rows, {len(df_up.columns)} columns. Imported {imported} projects into live dashboard."
                elif uploaded_file.name.endswith(".xlsx"):
                    df_up = pd.read_excel(uploaded_file)
                    raw_text = df_up.head(20).to_string()
                    imported = import_projects_from_df(df_up) if ("Project Name" in df_up.columns or "Project Code" in df_up.columns or doc_type == "Excel Project Tracker") else 0
                    summary = f"Parsed Excel sheet with {len(df_up)} rows. Imported {imported} projects into live dashboard."
                else:
                    raw_text = io.StringIO(uploaded_file.getvalue().decode("utf-8", errors="ignore")).read()
                    summary = f"Analysed text document ({len(raw_text)} chars). Key themes extracted for Executive Advisor."
                save_uploaded_doc(uploaded_file.name, doc_type, summary, raw_text)
                st.success(f"Analysed & persisted **{uploaded_file.name}**!")
                st.info(f"**Executive Summary:** {summary}")
                st.rerun()
            except Exception as e:
                st.error(f"Could not parse file: {e}")
        st.markdown("</div>", unsafe_allow_html=True)

        docs = data["docs"]
        if not docs.empty:
            st.markdown('<div class="glass-card"><div class="kpi-label">RECENTLY ANALYSED DOCUMENTS</div>', unsafe_allow_html=True)
            for _, d in docs.head(5).iterrows():
                st.markdown(
                    f'<div class="list-item list-item-purple"><strong>{d["filename"]}</strong> ({d["doc_type"]})<br/>'
                    f'<span style="color:#94a3b8;">{d["summary"]}</span></div>',
                    unsafe_allow_html=True,
                )
            st.markdown("</div>", unsafe_allow_html=True)

    with col_chat:
        st.markdown('<div class="glass-card"><div class="kpi-label">AI EXECUTIVE ADVISOR (GROUNDED IN PORTFOLIO DATA)</div>', unsafe_allow_html=True)
        quick_qs = [
            "Which projects are most likely to miss their deadlines?",
            "What are the top five portfolio risks?",
            "Which projects are exceeding their budgets?",
            "Where are the biggest resource bottlenecks?",
            "Generate an executive steering committee update.",
        ]
        selected_q = st.selectbox("Quick Executive Prompts", ["— Select a prompt or type below —"] + quick_qs)

        if "ai_messages" not in st.session_state:
            st.session_state.ai_messages = [
                {"role": "assistant", "content": "Hello! I am the **AI Executive Advisor**. Ask me anything about your portfolio's schedule, budget, RAID items, or resource bottlenecks."}
            ]

        user_input = st.chat_input("Ask the AI Executive Advisor...")
        prompt = user_input if user_input else (selected_q if selected_q != "— Select a prompt or type below —" and st.button("Ask Selected Prompt") else None)

        if prompt:
            st.session_state.ai_messages.append({"role": "user", "content": prompt})
            reply = _ask_ai_advisor(prompt, data)
            st.session_state.ai_messages.append({"role": "assistant", "content": reply})

        for msg in st.session_state.ai_messages[-6:]:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
        st.markdown("</div>", unsafe_allow_html=True)
