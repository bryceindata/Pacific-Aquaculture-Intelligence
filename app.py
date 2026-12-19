"""
Pacific Aquaculture Intelligence
Enterprise dark-mode Streamlit application shell.

This modernization updates the presentation layer while preserving the existing
dashboard modules, calculations, data pipelines, and interactive controls.
"""

from __future__ import annotations

import streamlit as st
import plotly.io as pio

from dashboard.executive_overview import render_executive_overview
from dashboard.commercial_intelligence import render_commercial
from dashboard.production_intelligence import render_production
from dashboard.environmental_intelligence import render_environmental
from dashboard.decision_center import render_decision_center
from dashboard.scenario_simulator import render_scenario_simulator


# ---------------------------------------------------------------------------
# App configuration and global chart theme
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Pacific Aquaculture Intelligence",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

pio.templates.default = "plotly_dark"


# ---------------------------------------------------------------------------
# Enterprise dark design system
# ---------------------------------------------------------------------------

st.markdown(
    """
    <style>
    :root {
        --pai-bg: #0E1117;
        --pai-sidebar: #111827;
        --pai-card: #1E293B;
        --pai-surface: #273449;
        --pai-text: #F8FAFC;
        --pai-muted: #94A3B8;
        --pai-blue: #3B82F6;
        --pai-green: #22C55E;
        --pai-amber: #F59E0B;
        --pai-red: #EF4444;
        --pai-border: #334155;
    }

    html, body, [data-testid="stAppViewContainer"],
    [data-testid="stMain"], .stApp {
        background: var(--pai-bg) !important;
        color: var(--pai-text) !important;
        font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                     BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    [data-testid="stHeader"] {
        background: rgba(14, 17, 23, 0.96) !important;
    }

    [data-testid="stSidebar"] {
        background: var(--pai-sidebar) !important;
        border-right: 1px solid var(--pai-border);
    }
    [data-testid="stSidebar"] > div:first-child {
        background: var(--pai-sidebar) !important;
    }
    [data-testid="stSidebar"] * {
        color: var(--pai-text);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 1.8rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4, p, label, span, div {
        color: inherit;
    }
    h1, h2, h3 {
        letter-spacing: -0.025em;
    }
    h1 {
        font-size: clamp(1.65rem, 2.2vw, 2.15rem) !important;
        font-weight: 750 !important;
    }
    h2 {
        font-size: 1.35rem !important;
        font-weight: 700 !important;
    }
    h3 {
        font-size: 1.05rem !important;
        font-weight: 650 !important;
    }
    [data-testid="stCaptionContainer"],
    .stCaption, small {
        color: var(--pai-muted) !important;
    }

    .pai-hero {
        background: linear-gradient(120deg, #17243A 0%, #1E293B 58%, #172033 100%);
        border: 1px solid var(--pai-border);
        border-radius: 16px;
        padding: 1.35rem 1.55rem;
        margin: 0 0 1.35rem 0;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.18);
    }
    .pai-eyebrow {
        color: #93C5FD !important;
        font-size: 0.72rem;
        font-weight: 750;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 0.45rem;
    }
    .pai-title {
        color: var(--pai-text) !important;
        font-size: clamp(1.6rem, 2.4vw, 2.15rem);
        font-weight: 780;
        line-height: 1.15;
        margin: 0 0 0.45rem 0;
    }
    .pai-subtitle {
        color: #CBD5E1 !important;
        font-size: 0.94rem;
        margin: 0;
        max-width: 900px;
        line-height: 1.55;
    }
    .pai-status {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        color: #BBF7D0 !important;
        background: rgba(34, 197, 94, 0.10);
        border: 1px solid rgba(34, 197, 94, 0.28);
        border-radius: 999px;
        padding: 0.32rem 0.65rem;
        font-size: 0.72rem;
        font-weight: 650;
        white-space: nowrap;
    }
    .pai-status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--pai-green);
        display: inline-block;
    }

    [data-testid="stMetric"] {
        background: var(--pai-card);
        border: 1px solid var(--pai-border);
        border-radius: 13px;
        padding: 0.95rem 1rem;
        min-height: 112px;
    }
    [data-testid="stMetricLabel"] {
        color: var(--pai-muted) !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
    }
    [data-testid="stMetricValue"] {
        color: var(--pai-text) !important;
        font-size: clamp(1.35rem, 2vw, 1.85rem) !important;
        font-weight: 760 !important;
    }
    [data-testid="stMetricDelta"] {
        font-size: 0.75rem !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"],
    [data-testid="stExpander"],
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border-color: var(--pai-border) !important;
    }
    [data-testid="stExpander"] {
        background: var(--pai-card) !important;
        border-radius: 11px !important;
    }
    [data-testid="stExpander"] summary {
        color: var(--pai-text) !important;
    }

    /* Inputs and selection controls */
    [data-baseweb="select"] > div,
    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div,
    [data-testid="stDateInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea {
        background: var(--pai-surface) !important;
        color: var(--pai-text) !important;
        border-color: var(--pai-border) !important;
        border-radius: 8px !important;
    }
    [data-baseweb="popover"], [data-baseweb="menu"],
    [role="listbox"], [role="option"] {
        background: var(--pai-card) !important;
        color: var(--pai-text) !important;
    }
    [data-baseweb="tag"] {
        background: #1D4ED8 !important;
        color: #FFFFFF !important;
    }
    input, textarea {
        color-scheme: dark;
    }

    /* Buttons */
    .stButton > button, .stDownloadButton > button,
    [data-testid="stFormSubmitButton"] button {
        background: var(--pai-blue) !important;
        color: #FFFFFF !important;
        border: 1px solid #2563EB !important;
        border-radius: 8px !important;
        font-weight: 650 !important;
        min-height: 2.45rem;
        transition: filter 120ms ease, transform 120ms ease;
    }
    .stButton > button:hover, .stDownloadButton > button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        filter: brightness(1.12);
        border-color: #60A5FA !important;
    }
    button[kind="secondary"] {
        background: var(--pai-surface) !important;
        border-color: var(--pai-border) !important;
    }

    /* Tabs, alerts, and separators */
    [data-testid="stTabs"] [role="tab"] {
        color: var(--pai-muted) !important;
    }
    [data-testid="stTabs"] [aria-selected="true"] {
        color: #93C5FD !important;
        border-bottom-color: var(--pai-blue) !important;
    }
    [data-testid="stAlert"] {
        background: var(--pai-card) !important;
        border: 1px solid var(--pai-border) !important;
        border-radius: 10px !important;
        color: var(--pai-text) !important;
    }
    hr {
        border-color: var(--pai-border) !important;
        opacity: 0.7;
    }

    /* Plotly charts and dataframe wrappers */
    [data-testid="stPlotlyChart"] {
        background: var(--pai-card);
        border: 1px solid var(--pai-border);
        border-radius: 12px;
        padding: 0.35rem;
        overflow: hidden;
    }
    [data-testid="stDataFrame"] {
        background: var(--pai-card) !important;
        border-radius: 10px;
        overflow: hidden;
    }

    /* Sidebar navigation */
    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 0.35rem;
    }
    [data-testid="stSidebar"] [role="radio"] {
        background: transparent;
        border-radius: 8px;
        padding: 0.45rem 0.55rem;
    }
    [data-testid="stSidebar"] [role="radio"]:hover {
        background: rgba(59, 130, 246, 0.12);
    }
    [data-testid="stSidebar"] [aria-checked="true"] {
        background: rgba(59, 130, 246, 0.18);
        border-left: 3px solid var(--pai-blue);
    }

    @media (max-width: 768px) {
        .block-container {
            padding: 1rem 1rem 2rem 1rem;
        }
        .pai-hero {
            padding: 1rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Navigation and page shell
# ---------------------------------------------------------------------------

PAGES = {
    "Executive overview": {
        "icon": "◈",
        "section": "MANAGEMENT",
        "render": render_executive_overview,
        "description": "Commercial performance, production readiness, and environmental signals.",
    },
    "Commercial intelligence": {
        "icon": "↗",
        "section": "INTELLIGENCE",
        "render": render_commercial,
        "description": "Revenue, product economics, channel mix, and market performance.",
    },
    "Production intelligence": {
        "icon": "⌁",
        "section": "INTELLIGENCE",
        "render": render_production,
        "description": "Harvest planning, confirmed orders, inventory, and operational alignment.",
    },
    "Environmental intelligence": {
        "icon": "◎",
        "section": "INTELLIGENCE",
        "render": render_environmental,
        "description": "Site observations and environmental screening signals.",
    },
    "Next-best-action & tracking": {
        "icon": "✓",
        "section": "DECISION SUPPORT",
        "render": render_decision_center,
        "description": "Prioritized recommendations, ownership, status, and action tracking.",
    },
    "Financial scenario simulator": {
        "icon": "◇",
        "section": "DECISION SUPPORT",
        "render": render_scenario_simulator,
        "description": "Compare baseline and proposed commercial assumptions before acting.",
    },
}

with st.sidebar:
    st.markdown(
        """
        <div style="padding:0.45rem 0 1rem 0;">
            <div style="font-size:1.8rem;line-height:1.2;">🌊</div>
            <div style="font-size:1.02rem;font-weight:760;color:#F8FAFC;">
                PACIFIC AQUACULTURE
            </div>
            <div style="font-size:0.78rem;font-weight:650;color:#60A5FA;letter-spacing:0.08em;">
                INTELLIGENCE
            </div>
            <div style="font-size:0.72rem;color:#94A3B8;margin-top:0.35rem;">
                Research-to-commercialization decision support
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="font-size:0.68rem;font-weight:750;letter-spacing:0.12em;'
        'color:#64748B;margin:0.35rem 0 0.45rem 0;">WORKSPACE</div>',
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "Navigate dashboard",
        options=list(PAGES.keys()),
        format_func=lambda name: f"{PAGES[name]['icon']}  {name}",
        label_visibility="collapsed",
        key="pai_navigation",
    )

    st.markdown("---")
    st.markdown(
        """
        <div style="font-size:0.68rem;font-weight:750;letter-spacing:0.12em;
                    color:#64748B;margin-bottom:0.45rem;">DATA ENVIRONMENT</div>
        <div style="background:#1E293B;border:1px solid #334155;border-radius:9px;
                    padding:0.7rem 0.75rem;">
            <div style="font-size:0.8rem;font-weight:650;color:#F8FAFC;">
                Demonstration workspace
            </div>
            <div style="font-size:0.72rem;color:#94A3B8;margin-top:0.25rem;">
                Synthetic sample data · Not connected to live farm systems
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("Pacific Aquaculture Intelligence · Portfolio demonstration")


# ---------------------------------------------------------------------------
# Executive header
# ---------------------------------------------------------------------------

page_info = PAGES[selected_page]

st.markdown(
    f"""
    <section class="pai-hero">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;
                    gap:1rem;flex-wrap:wrap;">
            <div>
                <div class="pai-eyebrow">PACIFIC AQUACULTURE INTELLIGENCE / {page_info["section"]}</div>
                <div class="pai-title">🌊 Pacific Aquaculture Intelligence</div>
                <p class="pai-subtitle">
                    Decision intelligence for regenerative aquaculture —
                    connecting production, environmental observations, and commercial performance.
                </p>
            </div>
            <div class="pai-status">
                <span class="pai-status-dot"></span>
                DEMO ENVIRONMENT
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div style="display:flex;align-items:center;justify-content:space-between;
                gap:1rem;flex-wrap:wrap;margin:0.2rem 0 1rem 0;">
        <div>
            <div style="font-size:1.25rem;font-weight:730;color:#F8FAFC;">
                {selected_page}
            </div>
            <div style="font-size:0.82rem;color:#94A3B8;margin-top:0.2rem;">
                {page_info["description"]}
            </div>
        </div>
        <div style="font-size:0.72rem;color:#94A3B8;">
            HAWAIʻI & PACIFIC ISLANDS · DECISION SUPPORT
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Existing analytical modules — intentionally preserved
# ---------------------------------------------------------------------------

page_info["render"]()


# ---------------------------------------------------------------------------
# Footer and data-use notice
# ---------------------------------------------------------------------------

st.markdown("---")
st.markdown(
    """
    <div style="display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;
                color:#64748B;font-size:0.70rem;">
        <span>Pacific Aquaculture Intelligence · Enterprise analytics prototype</span>
        <span>Validate all assumptions, thresholds, and recommendations with qualified operators.</span>
    </div>
    """,
    unsafe_allow_html=True,
)
