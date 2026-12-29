import streamlit as st


def inject_custom_css() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap');

        :root {
            --bg-primary: #060b19;
            --bg-secondary: #0b132b;
            --glass-bg: rgba(15, 23, 42, 0.72);
            --glass-border: rgba(56, 189, 248, 0.22);
            --neon-cyan: #00f0ff;
            --neon-purple: #a855f7;
            --emerald: #10b981;
            --amber: #f59e0b;
            --red: #ef4444;
            --text-primary: #f8fafc;
            --text-muted: #94a3b8;
        }

        /* Global App Background */
        .stApp {
            background: radial-gradient(circle at 15% 10%, rgba(0, 240, 255, 0.08) 0%, transparent 35%),
                        radial-gradient(circle at 85% 20%, rgba(168, 85, 247, 0.09) 0%, transparent 35%),
                        linear-gradient(180deg, #060b19 0%, #091128 50%, #060b19 100%);
            font-family: 'Inter', sans-serif;
            color: var(--text-primary);
        }

        /* Hide Streamlit default chrome */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: transparent;
            height: 0.5rem;
        }
        .block-container {
            padding-top: 1.2rem !important;
            padding-bottom: 2rem !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
            max-width: 100% !important;
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #070d1f 0%, #0b132b 100%);
            border-right: 1px solid rgba(0, 240, 255, 0.16);
        }
        section[data-testid="stSidebar"] .stRadio > label {
            color: #94a3b8 !important;
            font-weight: 600;
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }

        /* Glassmorphism Card */
        .glass-card {
            background: var(--glass-bg);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid var(--glass-border);
            border-radius: 14px;
            padding: 16px 18px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.06);
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
            margin-bottom: 12px;
        }
        .glass-card:hover {
            border-color: rgba(0, 240, 255, 0.48);
            box-shadow: 0 10px 36px rgba(0, 240, 255, 0.12);
        }

        /* KPI Card */
        .kpi-card {
            background: linear-gradient(145deg, rgba(15, 23, 42, 0.85), rgba(11, 19, 43, 0.92));
            border: 1px solid rgba(56, 189, 248, 0.22);
            border-radius: 14px;
            padding: 14px 16px;
            position: relative;
            overflow: hidden;
            box-shadow: 0 6px 24px rgba(0, 0, 0, 0.32);
        }
        .kpi-card::before {
            content: "";
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, var(--neon-cyan), var(--neon-purple));
        }
        .kpi-label {
            font-size: 0.72rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.07em;
            color: #94a3b8;
            margin-bottom: 6px;
        }
        .kpi-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.75rem;
            font-weight: 700;
            color: #f8fafc;
            line-height: 1.15;
        }
        .kpi-delta {
            font-size: 0.76rem;
            font-weight: 600;
            margin-top: 6px;
        }

        /* Section Header */
        .section-header {
            display: flex;
            align-items: center;
            gap: 10px;
            margin: 18px 0 10px 0;
            padding-bottom: 6px;
            border-bottom: 1px solid rgba(56, 189, 248, 0.18);
        }
        .section-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.05rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            background: linear-gradient(90deg, #f8fafc, #00f0ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .section-badge {
            font-size: 0.68rem;
            font-weight: 600;
            padding: 2px 8px;
            border-radius: 999px;
            background: rgba(0, 240, 255, 0.12);
            color: #00f0ff;
            border: 1px solid rgba(0, 240, 255, 0.3);
        }

        /* Top Control Tower Header */
        .ct-header {
            background: linear-gradient(90deg, rgba(15, 23, 42, 0.92), rgba(23, 37, 84, 0.82), rgba(15, 23, 42, 0.92));
            border: 1px solid rgba(0, 240, 255, 0.28);
            border-radius: 16px;
            padding: 16px 22px;
            margin-bottom: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 8px 32px rgba(0, 240, 255, 0.08);
        }
        .ct-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.5rem;
            font-weight: 700;
            letter-spacing: 0.03em;
            color: #ffffff;
            margin: 0;
        }
        .ct-tagline {
            font-size: 0.8rem;
            color: #00f0ff;
            letter-spacing: 0.06em;
            margin-top: 2px;
        }
        .demo-pill {
            background: rgba(245, 158, 11, 0.16);
            color: #fbbf24;
            border: 1px solid rgba(245, 158, 11, 0.45);
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.05em;
        }
        .ai-pill {
            background: rgba(168, 85, 247, 0.18);
            color: #e9d5ff;
            border: 1px solid rgba(168, 85, 247, 0.5);
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        /* RAG Badges */
        .rag-green { color: #10b981; font-weight: 700; }
        .rag-amber { color: #f59e0b; font-weight: 700; }
        .rag-red { color: #ef4444; font-weight: 700; }

        /* Escalation & Insight Items */
        .list-item {
            padding: 10px 12px;
            border-radius: 10px;
            background: rgba(15, 23, 42, 0.6);
            border-left: 3px solid #00f0ff;
            margin-bottom: 8px;
            font-size: 0.84rem;
        }
        .list-item-red { border-left-color: #ef4444; }
        .list-item-amber { border-left-color: #f59e0b; }
        .list-item-purple { border-left-color: #a855f7; }
        .list-item-green { border-left-color: #10b981; }
        </style>
        """,
        unsafe_allow_html=True,
    )
