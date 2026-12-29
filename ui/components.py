import streamlit as st


def render_kpi_card(label: str, value: str, delta: str = "", delta_color: str = "#00f0ff") -> None:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-delta" style="color: {delta_color};">{delta}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_header(title: str, badge: str = "") -> None:
    badge_html = f'<span class="section-badge">{badge}</span>' if badge else ""
    st.markdown(
        f"""
        <div class="section-header">
            <div class="section-title">{title}</div>
            {badge_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_control_tower_header(reporting_period: str, ai_status: str) -> None:
    st.markdown(
        f"""
        <div class="ct-header">
            <div style="display:flex; align-items:center; gap:14px;">
                <div style="width:44px; height:44px; border-radius:12px;
                            background:linear-gradient(135deg,#00f0ff,#a855f7);
                            display:flex; align-items:center; justify-content:center;
                            font-weight:800; font-size:1.1rem; color:#060b19;
                            box-shadow:0 0 18px rgba(0,240,255,0.45);">
                    CT
                </div>
                <div>
                    <div class="ct-title">AI PROJECT DELIVERY CONTROL TOWER</div>
                    <div class="ct-tagline">Driving Strategic Delivery &nbsp;|&nbsp; Predicting Risks &nbsp;|&nbsp; Enabling Decisions</div>
                </div>
            </div>
            <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                <span class="demo-pill">DEMO DATA ACTIVE</span>
                <span class="section-badge">Period: {reporting_period}</span>
                <span class="ai-pill">● AI Engine: {ai_status}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
