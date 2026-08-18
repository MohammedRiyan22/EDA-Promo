"""
EDA Promo — AI-Powered Automated Exploratory Data Analysis
==========================================================

A production-ready, no-code data analytics dashboard built with
Streamlit.  Users upload a dataset and instantly receive:

- Automatic data-type detection
- Dataset overview & quality metrics
- Professional visualizations (Plotly)
- One-click data cleaning
- AI-generated insights in plain language
- Downloadable cleaned data and charts

Run with::

    streamlit run app.py
"""

from __future__ import annotations

import io
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from modules import (
    config,
    data_loader,
    insights,
    preprocessing,
    report_generator,
    utils,
    visualization,
)


# ======================================================================
# 1. PAGE CONFIGURATION & STYLING
# ======================================================================

st.set_page_config(
    page_title=f"{config.APP_NAME} — {config.APP_TAGLINE}",
    page_icon=config.APP_ICON,
    layout=config.PAGE_LAYOUT,
    initial_sidebar_state="expanded",
    menu_items=config.PAGE_MENU_ITEMS,
)

# ---- Inject modern CSS ------------------------------------------------
_CSS = """
<style>
    /* ---------- Global ---------- */
    /* NOTE: we never hard-code a page background here. Streamlit's own theme
       controls it, so all text stays readable in both light and dark mode. */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }
    /* ---------- Typography ---------- */
    /* Headings inherit Streamlit's theme text color (readable in both modes). */
    h1, h2, h3, h4 {
        font-family: 'Segoe UI', -apple-system, sans-serif;
    }
    /* ---------- Hero header ---------- */
    .hero-header {
        background: linear-gradient(135deg, #4F46E5 0%, #06B6D4 100%);
        border-radius: 16px;
        padding: 2rem 2.5rem;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 24px rgba(79, 70, 229, 0.25);
        position: relative;
        overflow: hidden;
    }
    .hero-header h1 {
        color: white;
        font-size: 2.2rem;
        margin: 0 0 0.3rem 0;
        font-weight: 700;
    }
    .hero-header p {
        color: rgba(255,255,255,0.92);
        font-size: 1.1rem;
        margin: 0;
    }
    .hero-header .badge {
        display: inline-block;
        background: rgba(255,255,255,0.2);
        border: 1px solid rgba(255,255,255,0.35);
        padding: 2px 12px;
        border-radius: 999px;
        font-size: 0.75rem;
        margin-top: 8px;
        letter-spacing: 0.5px;
    }
    /* ---------- Metric cards ---------- */
    /* Theme-neutral translucent slate surface: subtle in light mode, subtle in
       dark mode, never fights Streamlit's theme. */
    div[data-testid="stMetric"] {
        background: rgba(148, 163, 184, 0.08);
        border-radius: 12px;
        padding: 12px 16px;
        border: 1px solid rgba(148, 163, 184, 0.20);
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    div[data-testid="stMetric"] label {
        color: inherit;
        opacity: 0.72;
        font-size: 0.85rem;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #4F46E5;
        font-size: 1.6rem;
        font-weight: 700;
    }
    /* ---------- Cards ---------- */
    .card {
        background: rgba(148, 163, 184, 0.08);
        border-radius: 12px;
        border: 1px solid rgba(148, 163, 184, 0.18);
        padding: 1.25rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .card-title {
        font-size: 1.05rem;
        font-weight: 600;
        color: inherit;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    /* ---------- Insight cards ---------- */
    .insight-box {
        background: rgba(148, 163, 184, 0.08);
        border-radius: 10px;
        border-left: 4px solid #4F46E5;
        padding: 12px 18px;
        margin-bottom: 10px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        transition: transform 0.15s ease;
    }
    .insight-box:hover {
        transform: translateX(3px);
    }
    .insight-cat {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        color: #6366F1;
        margin-bottom: 2px;
    }
    .insight-msg {
        font-size: 0.95rem;
        color: inherit;
        line-height: 1.5;
    }
    /* ---------- Type badges ---------- */
    .type-badge {
        display: inline-block;
        padding: 3px 12px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 500;
        margin: 3px 4px 3px 0;
        border: 1px solid rgba(148, 163, 184, 0.30);
    }
    /* ---------- Buttons ---------- */
    .stButton > button {
        border-radius: 10px;
        border: none;
        font-weight: 500;
        padding: 0.5rem 1.4rem;
        transition: all 0.2s ease;
        box-shadow: 0 2px 6px rgba(79,70,229,0.15);
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(79,70,229,0.3);
    }
    /* ---------- Expanders ---------- */
    details[data-testid="stExpander"] {
        background: rgba(148, 163, 184, 0.06);
        border-radius: 10px;
        border: 1px solid rgba(148, 163, 184, 0.18);
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    /* ---------- Tabs ---------- */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        background: rgba(148, 163, 184, 0.08);
        border-radius: 8px 8px 0 0;
        padding: 8px 18px;
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-bottom: none;
    }
    .stTabs [aria-selected="true"] {
        background: #4F46E5 !important;
        color: white !important;
    }
    /* ---------- File uploader ---------- */
    [data-testid="stFileUploader"] {
        background: rgba(148, 163, 184, 0.06);
        border-radius: 12px;
        padding: 1rem;
        border: 2px dashed rgba(148, 163, 184, 0.45);
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #4F46E5;
    }
    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] {
        border-right: 1px solid rgba(148, 163, 184, 0.18);
    }
    section[data-testid="stSidebar"] .block-container {
        padding-top: 1.2rem;
    }
    /* ---------- DataFrame ---------- */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid rgba(148, 163, 184, 0.18);
    }
    /* ---------- Download button ---------- */
    .stDownloadButton > button {
        background: #10B981;
        color: white;
        border-radius: 10px;
        border: none;
        font-weight: 500;
    }
    .stDownloadButton > button:hover {
        background: #059669;
        color: white;
    }
    /* ---------- Scrollbar ---------- */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: rgba(148, 163, 184, 0.10);
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(148, 163, 184, 0.35);
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(148, 163, 184, 0.55);
    }
    /* ---------- Progress ---------- */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #4F46E5, #06B6D4);
    }
    /* ---------- Responsive ---------- */
    @media (max-width: 768px) {
        .hero-header { padding: 1.2rem 1.5rem; }
        .hero-header h1 { font-size: 1.5rem; }
        .block-container { padding-top: 0.8rem; }
    }
</style>
"""

st.markdown(_CSS, unsafe_allow_html=True)


# ======================================================================
# 2. APPLICATION STATE
# ======================================================================

def _init_state() -> None:
    """Initialize all session-state keys used by the app."""
    defaults = {
        "raw_df": None,
        "clean_df": None,
        "loaded_file_name": None,
        "column_types": None,
        "cleaning_history": [],
        "active_section": "Upload Data",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


_init_state()


# ======================================================================
# 3. UI HELPERS
# ======================================================================

def render_hero() -> None:
    """Render the hero header banner."""
    st.markdown(
        f"""
        <div class="hero-header">
            <h1>{config.APP_ICON} {config.APP_NAME}</h1>
            <p>{config.APP_TAGLINE}</p>
            <span class="badge">v{config.APP_VERSION}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_row(df: pd.DataFrame) -> None:
    """Render the key dataset metrics as Streamlit metric cards."""
    n_rows, n_cols = df.shape
    missing_total = int(df.isna().sum().sum())
    dup_count = utils.get_duplicate_count(df)
    mem = utils.get_memory_usage(df)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("📏 Rows", f"{n_rows:,}")
    c2.metric("🗂️ Columns", f"{n_cols}")
    c3.metric("⚠️ Missing", f"{missing_total:,}")
    c4.metric("🔁 Duplicates", f"{dup_count:,}")
    c5.metric("💾 Memory", config.format_bytes(mem))


def render_type_badges(types: Dict[str, List[str]]) -> None:
    """Render detected column-type groups as colored badges."""
    if not types:
        st.info("No columns detected.")
        return

    for type_name in config.COLUMN_TYPE_ORDER:
        cols = types.get(type_name, [])
        if not cols:
            continue
        color = config.COLUMN_TYPE_COLORS.get(type_name, "#64748B")
        icon = config.COLUMN_TYPE_ICONS.get(type_name, "📄")
        badges = " ".join(
            f'<span class="type-badge" style="background:{color}18;color:{color}">'
            f"{icon} {col}</span>"
            for col in cols
        )
        st.markdown(
            f"""
            <div class="card" style="margin-bottom:8px">
                <div class="card-title">{icon} {type_name}
                    <span style="font-size:0.8rem;opacity:0.7">({len(cols)})</span>
                </div>
                {badges}
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_insight_card(insight: Dict[str, str]) -> None:
    """Render a single AI insight as a styled card."""
    severity = insight.get("severity", "info")
    color_map = {
        "critical": config.DANGER_COLOR,
        "warning": config.ACCENT_COLOR,
        "info": config.PRIMARY_COLOR,
        "success": config.SUCCESS_COLOR,
    }
    color = color_map.get(severity, config.SECONDARY_COLOR)

    st.markdown(
        f"""
        <div class="insight-box" style="border-left-color:{color}">
            <div class="insight-cat" style="color:{color}">
                {insight.get("icon", "💡")} {insight.get("category", "Insight")}
            </div>
            <div class="insight-msg">{insight.get("message", "")}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def get_active_df() -> pd.DataFrame:
    """Return the currently-active dataframe (cleaned if available)."""
    return st.session_state.clean_df if st.session_state.clean_df is not None else st.session_state.raw_df


# ======================================================================
# 4. SIDEBAR NAVIGATION
# ======================================================================

def render_sidebar() -> Optional[str]:
    """Render the sidebar navigation and return the selected section."""
    with st.sidebar:
        st.markdown(
            f"""
            <div style="text-align:center;padding:0.5rem 0 1rem 0">
                <div style="font-size:2.2rem">{config.APP_ICON}</div>
                <div style="font-size:1.15rem;font-weight:700">
                    {config.APP_NAME}
                </div>
                <div style="font-size:0.78rem;opacity:0.7">
                    {config.APP_TAGLINE}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        # Navigation items with icons
        nav_items = {
            "Upload Data": "📤",
            "Dataset Summary": "📋",
            "Data Cleaning": "🧹",
            "Auto Visualization": "📊",
            "Custom Visualization": "🎨",
            "AI Insights": "🧠",
            "Downloads": "⬇️",
        }

        selected = None
        for label, icon in nav_items.items():
            active = st.session_state.active_section == label
            btn_style = (
                "width:100%;text-align:left;background:#4F46E5;color:white;"
                "border-radius:10px;border:none;padding:0.55rem 1rem;"
                "margin-bottom:4px;font-size:0.95rem;font-weight:500;"
            ) if active else (
                "width:100%;text-align:left;background:transparent;"
                "border-radius:10px;border:none;padding:0.55rem 1rem;"
                "margin-bottom:4px;font-size:0.95rem;"
            )
            if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
                st.session_state.active_section = label
                selected = label

        st.divider()

        # About box
        st.markdown(
            f"""
            <div style="background:rgba(148,163,184,0.10);border-radius:10px;padding:0.8rem 1rem;font-size:0.8rem">
                <strong>💡 Tip:</strong> Upload a CSV or Excel file to get
                started.  Your data stays in the browser session.
                <div style="margin-top:6px;font-size:0.72rem;opacity:0.6">
                    {config.APP_NAME} v{config.APP_VERSION}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    return selected or st.session_state.active_section


# ======================================================================
# 5. UPLOAD DATA SECTION
# ======================================================================

def render_upload_section() -> None:
    """Render the file-upload landing page."""
    render_hero()

    st.markdown(
        """
        <div class="card">
            <div class="card-title">📤 Upload Your Dataset</div>
            <p style="opacity:0.75;font-size:0.95rem">
                Supported formats: <strong>CSV</strong>, <strong>XLSX</strong>, <strong>XLS</strong>.
                Upload a file to begin automatic analysis.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # File uploader with type filter
    uploaded = st.file_uploader(
        "Choose a dataset file",
        type=config.ALLOWED_EXTENSIONS,
        help=f"Maximum file size: {config.MAX_UPLOAD_SIZE_BYTES // (1024 * 1024)} MB",
    )

    if uploaded is not None:
        is_valid, error_msg = data_loader.validate_upload(uploaded)
        if not is_valid:
            st.error(f"❌ {error_msg}")
            return

        file_bytes = uploaded.getvalue()
        file_name = uploaded.name

        # Excel sheet selection if applicable
        sheet_name = None
        if file_name.lower().endswith((".xlsx", ".xls")):
            sheets = data_loader.get_excel_sheets(file_bytes, file_name)
            if len(sheets) > 1:
                sheet_name = st.selectbox("Select sheet", sheets, key="sheet_selector")

        # Load with progress indicator
        progress = st.progress(0, text="Loading file...")
        try:
            progress.progress(20, text="Parsing file structure...")
            df = data_loader.load_dataframe(file_bytes, file_name, sheet_name)
            progress.progress(60, text="Detecting column types...")
            types = utils.detect_column_types(df)
            progress.progress(85, text="Computing statistics...")
            _ = utils.get_basic_statistics(df)
            progress.progress(100, text="Done!")

            # Save to session state
            st.session_state.raw_df = df
            st.session_state.clean_df = None
            st.session_state.loaded_file_name = file_name
            st.session_state.column_types = types
            st.session_state.cleaning_history = []

            st.success(f"✅ Successfully loaded '{file_name}'!")

            # Show quick preview
            st.markdown(
                f"""
                <div class="card" style="margin-top:1rem">
                    <div class="card-title">✅ File Loaded Successfully</div>
                    <p style="font-size:0.95rem">
                        <strong>{len(df):,}</strong> rows × <strong>{len(df.columns)}</strong> columns ready for analysis.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Show a preview table
            with st.expander("👀 Preview First 100 Rows", expanded=False):
                st.dataframe(df.head(config.PREVIEW_ROWS), use_container_width=True)

        except Exception as exc:
            progress.empty()
            st.error(f"❌ Failed to load file: {exc}")
    else:
        # Show placeholder / brand message when no file is uploaded
        c1, c2 = st.columns([1.2, 1])
        with c1:
            st.markdown(
                """
                ### 🚀 What you can do

                | Feature | Description |
                |---|---|
                | 📊 **Auto Visualization** | 16+ chart types generated automatically |
                | 🧹 **Data Cleaning** | One-click dedup, imputation, encoding & scaling |
                | 🧠 **AI Insights** | Plain-language findings about your data |
                | ⬇️ **Downloads** | Cleaned data, charts & full HTML report |

                Upload a file on the left to get started in under 10 seconds.
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                """
                ### 📂 Supported Files
                - **CSV** — Comma / tab separated
                - **XLSX** — Modern Excel format
                - **XLS** — Legacy Excel format

                #### Sample Dataset
                A sample dataset is generated with the app — check
                `sample_data/sample_sales_data.csv`.
                """,
                unsafe_allow_html=True,
            )
            # Load sample dataset button
            sample_path = config.ROOT_DIR / "sample_data" / "sample_sales_data.csv"
            if sample_path.exists():
                if st.button("📥 Load Sample Dataset", use_container_width=True):
                    try:
                        df = pd.read_csv(sample_path)
                        st.session_state.raw_df = df
                        st.session_state.clean_df = None
                        st.session_state.loaded_file_name = "sample_sales_data.csv"
                        st.session_state.column_types = utils.detect_column_types(df)
                        st.session_state.cleaning_history = []
                        st.success("✅ Sample dataset loaded! Use the sidebar to explore.")
                        st.rerun()
                    except Exception as exc:
                        st.error(f"❌ Could not load sample: {exc}")


# ======================================================================
# 6. DATASET SUMMARY SECTION
# ======================================================================

def render_summary_section(df: pd.DataFrame, types: Dict[str, List[str]]) -> None:
    """Render the full dataset overview."""
    st.subheader("📋 Dataset Summary")
    render_metric_row(df)
    st.divider()

    tab_overview, tab_types, tab_missing, tab_stats, tab_preview, tab_types_table = st.tabs(
        ["🗂️ Overview", "🧬 Column Types", "⚠️ Missing Values", "📐 Statistics", "👀 Preview", "🔍 Unique Values"]
    )

    with tab_overview:
        st.markdown("#### Dataset Overview")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                f"""
                <div class="card">
                    <div class="card-title">📏 Dimension</div>
                    <p style="font-size:0.95rem">
                        <strong>{len(df):,}</strong> rows<br>
                        <strong>{len(df.columns)}</strong> columns
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"""
                <div class="card">
                    <div class="card-title">💾 Memory Usage</div>
                    <p style="font-size:0.95rem">
                        <strong>{config.format_bytes(utils.get_memory_usage(df))}</strong><br>
                        <span style="opacity:0.7">deep=True (includes object strings)</span>
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Data types table
        st.markdown("#### Column Data Types")
        dtype_frame = pd.DataFrame(
            {
                "Column": df.columns,
                "Dtype": [str(df[col].dtype) for col in df.columns],
                "Non-Null": [int(df[col].notna().sum()) for col in df.columns],
                "Null %": [round(float(df[col].isna().mean() * 100), 2) for col in df.columns],
            }
        )
        st.dataframe(dtype_frame, use_container_width=True, hide_index=True)

    with tab_types:
        st.markdown("#### Automatic Column Type Detection")
        render_type_badges(types)

    with tab_missing:
        st.markdown("#### Missing Values")
        missing_summary = utils.get_missing_summary(df)
        if missing_summary.empty or missing_summary["Missing Count"].sum() == 0:
            st.success("🎉 No missing values found! The dataset is complete.")
        else:
            c1, c2 = st.columns([1, 1.4])
            with c1:
                st.dataframe(missing_summary, use_container_width=True, hide_index=True)
            with c2:
                # Missing value heatmap
                fig = visualization.missing_value_heatmap(df)
                st.plotly_chart(fig, use_container_width=True, config=utils.get_plotly_config())

    with tab_stats:
        st.markdown("#### Descriptive Statistics")
        stats = utils.get_basic_statistics(df)
        if stats.empty:
            st.info("ℹ️ No numeric columns available for descriptive statistics.")
        else:
            st.dataframe(stats, use_container_width=True)

    with tab_preview:
        st.markdown("#### Data Preview")
        st.dataframe(df.head(config.PREVIEW_ROWS), use_container_width=True)
        if len(df) > config.PREVIEW_ROWS:
            st.caption(f"Showing first {config.PREVIEW_ROWS} of {len(df):,} rows.")

    with tab_types_table:
        st.markdown("#### Unique Value Counts")
        unique_summary = utils.get_unique_summary(df)
        st.dataframe(unique_summary, use_container_width=True, hide_index=True)


# ======================================================================
# 7. DATA CLEANING SECTION
# ======================================================================

def render_cleaning_section(df: pd.DataFrame, types: Dict[str, List[str]]) -> None:
    """Render the interactive data-cleaning panel."""
    st.subheader("🧹 Data Cleaning Hub")
    st.caption("Preview changes before applying them.  All operations are reversible.")

    # --- View Cleaned Dataset button (always visible) -----------------
    view_btn = st.button(
        "👀 View Cleaned Dataset",
        use_container_width=True,
        help="Show the complete preview of the cleaned dataset.",
    )
    if view_btn:
        if st.session_state.clean_df is not None:
            st.markdown("#### 🧹 Cleaned Dataset Preview")
            st.dataframe(
                st.session_state.clean_df.head(config.PREVIEW_ROWS),
                use_container_width=True,
            )
            if len(st.session_state.clean_df) > config.PREVIEW_ROWS:
                st.caption(
                    f"Showing first {config.PREVIEW_ROWS} of "
                    f"{len(st.session_state.clean_df):,} rows."
                )
            st.success(
                f"✅ Cleaned dataset has {len(st.session_state.clean_df):,} rows "
                f"× {st.session_state.clean_df.shape[1]} columns."
            )
        else:
            st.info(
                "ℹ️ No cleaning has been applied yet. "
                "Configure cleaning options below and click **'✅ Apply Cleaning'** "
                "to generate the cleaned dataset."
            )

    st.divider()

    # Track whether any cleaning is active
    clean_ops: Dict[str, object] = {}

    # --- Tabs for operation groups ------------------------------------
    tab_general, tab_fill, tab_drop_cols, tab_rename, tab_transform = st.tabs(
        ["♻️ General", "🩹 Fill Missing", "🗑️ Drop / Rename", "🔧 Convert Types", "🤖 Encode / Scale"]
    )

    with tab_general:
        st.markdown("#### General Cleaning")
        c1, c2 = st.columns(2)
        with c1:
            remove_dups = st.toggle(
                "Remove duplicate rows",
                value=False,
                help="Drop rows that are exact copies of another row.",
            )
        with c2:
            drop_na = st.toggle(
                "Drop rows with missing values",
                value=False,
                help="Remove any row that contains at least one missing cell.",
            )
        if remove_dups:
            clean_ops["remove_duplicates"] = True
        if drop_na:
            clean_ops["drop_na"] = True

    with tab_fill:
        st.markdown("#### Fill Missing Values")
        missing_cols = df.columns[df.isna().any()].tolist()
        if not missing_cols:
            st.success("✅ No missing values in any column — nothing to fill!")
        else:
            fill_strategy = st.selectbox(
                "Fill strategy",
                list(config.FILL_STRATEGIES.keys()),
                help="Mean/Median work on numeric columns; Mode works on any column.",
            )
            fill_targets = st.multiselect(
                "Columns to fill",
                missing_cols,
                default=missing_cols,
            )

            constant_val = None
            if fill_strategy == "Constant":
                constant_val = st.text_input(
                    "Constant value",
                    value=config.DEFAULT_FILL_CONSTANT,
                    help="Value used to fill missing cells.",
                )

            if fill_targets:
                preview_df = preprocessing.fill_missing(
                    df,
                    fill_targets,
                    config.FILL_STRATEGIES[fill_strategy],
                    constant_value=constant_val,
                )
                with st.expander("👀 Preview Fill", expanded=False):
                    st.dataframe(
                        preview_df[fill_targets].head(20),
                        use_container_width=True,
                    )
                    before = int(df[fill_targets].isna().sum().sum())
                    after = int(preview_df[fill_targets].isna().sum().sum())
                    st.success(f"Missing cells: {before:,} → {after:,}")

                clean_ops["fill"] = {
                    "strategy": config.FILL_STRATEGIES[fill_strategy],
                    "columns": fill_targets,
                    "constant_value": constant_val,
                }

    with tab_drop_cols:
        st.markdown("#### Drop Columns")
        cols_to_drop = st.multiselect(
            "Select columns to drop",
            df.columns.tolist(),
            help="These columns will be removed from the dataset.",
        )
        if cols_to_drop:
            preview_drop = preprocessing.drop_columns(df, cols_to_drop)
            st.caption(f"After dropping {len(cols_to_drop)} column(s): {preview_drop.shape[0]:,} rows × {preview_drop.shape[1]} cols")
            clean_ops["drop_columns"] = cols_to_drop

        st.divider()
        st.markdown("#### Rename Columns")
        rename_map: Dict[str, str] = {}
        rename_col = st.selectbox(
            "Column to rename",
            df.columns.tolist(),
            key="rename_col_select",
        )
        new_name = st.text_input(
            "New name",
            key="rename_new_name",
            help="Enter the new column name.",
        )
        if rename_col and new_name.strip():
            rename_map[rename_col] = new_name.strip()
            preview_rename = preprocessing.rename_columns(df, rename_map)
            st.caption(f"'{rename_col}' → '{new_name.strip()}'")
            clean_ops["rename"] = rename_map

    with tab_transform:
        st.markdown("#### Convert Column Types")
        convert_col = st.selectbox(
            "Column to convert",
            df.columns.tolist(),
            key="convert_col_select",
        )
        target_type = st.selectbox(
            "Target type",
            ["int", "float", "str", "bool", "datetime", "category"],
            key="convert_target_type",
        )
        if convert_col:
            try:
                converted = preprocessing.convert_column_type(df, convert_col, target_type)
                with st.expander("👀 Preview Conversion", expanded=False):
                    st.dataframe(
                        pd.DataFrame({
                            "Original": df[convert_col].head(20).astype(str),
                            "Converted": converted[convert_col].head(20).astype(str),
                        }),
                        use_container_width=True,
                    )
                clean_ops["convert"] = {"column": convert_col, "target_type": target_type}
            except ValueError as exc:
                st.warning(f"⚠️ Conversion not possible: {exc}")

        st.divider()
        st.markdown("#### Encoding")
        encode_cols = st.multiselect(
            "Columns to encode (categorical)",
            (types.get(config.CATEGORICAL_TYPE, []) + types.get(config.BOOLEAN_TYPE, [])),
            help="Converts categorical text labels into numbers.",
        )
        encode_method = st.radio(
            "Encoding method",
            config.ENCODING_OPTIONS,
            horizontal=True,
        )
        if encode_cols:
            if encode_method == "Label Encoding":
                preview_encode = preprocessing.label_encode(df, encode_cols)
                clean_ops["label_encode"] = encode_cols
            else:
                preview_encode = preprocessing.one_hot_encode(df, encode_cols)
                clean_ops["one_hot_encode"] = encode_cols
            with st.expander("👀 Preview Encoding", expanded=False):
                st.dataframe(preview_encode.head(20), use_container_width=True)
            st.caption(
                f"Result: {preview_encode.shape[0]:,} rows × {preview_encode.shape[1]} cols"
                f" (was {df.shape[1]} cols)"
            )

        st.divider()
        st.markdown("#### Scaling")
        numeric_cols = types.get(config.NUMERICAL_TYPE, [])
        if not numeric_cols:
            st.info("ℹ️ No numeric columns available for scaling.")
        else:
            scale_cols = st.multiselect(
                "Columns to scale",
                numeric_cols,
                help="Scale numeric features to a common range.",
            )
            scale_method = st.selectbox(
                "Scaling method",
                config.SCALING_OPTIONS,
                help=(
                    "Min-Max → [0,1]; Standard → mean=0, std=1; "
                    "Robust → median-based, outlier-resistant."
                ),
            )
            if scale_cols:
                method_key = {
                    "Min-Max Scaling": "minmax",
                    "Standard Scaling": "standard",
                    "Robust Scaling": "robust",
                }.get(scale_method, "standard")
                preview_scale = preprocessing.scale_columns(df, scale_cols, method_key)
                with st.expander("👀 Preview Scaling", expanded=False):
                    st.dataframe(preview_scale[scale_cols].head(20), use_container_width=True)
                clean_ops["scale"] = {"columns": scale_cols, "method": method_key}

    # --- Apply / Reset buttons ----------------------------------------
    st.divider()

    c1, c2, c3 = st.columns([1, 1, 2])
    with c1:
        apply_btn = st.button(
            "✅ Apply Cleaning",
            use_container_width=True,
            disabled=not clean_ops,
        )
    with c2:
        reset_btn = st.button(
            "🔄 Reset to Original",
            use_container_width=True,
            disabled=st.session_state.clean_df is None,
        )

    if apply_btn:
        try:
            result = df.copy()

            # Apply operations in a safe order
            if clean_ops.get("drop_columns"):
                result = preprocessing.drop_columns(result, clean_ops["drop_columns"])

            if clean_ops.get("rename"):
                result = preprocessing.rename_columns(result, clean_ops["rename"])

            if clean_ops.get("remove_duplicates"):
                result = preprocessing.remove_duplicates(result)

            if clean_ops.get("drop_na"):
                result = preprocessing.drop_missing_rows(result)

            if clean_ops.get("fill"):
                result = preprocessing.fill_missing(
                    result,
                    clean_ops["fill"]["columns"],
                    clean_ops["fill"]["strategy"],
                    constant_value=clean_ops["fill"].get("constant_value"),
                )

            if clean_ops.get("convert"):
                result = preprocessing.convert_column_type(
                    result,
                    clean_ops["convert"]["column"],
                    clean_ops["convert"]["target_type"],
                )

            if clean_ops.get("label_encode"):
                result = preprocessing.label_encode(result, clean_ops["label_encode"])

            if clean_ops.get("one_hot_encode"):
                result = preprocessing.one_hot_encode(result, clean_ops["one_hot_encode"])

            if clean_ops.get("scale"):
                result = preprocessing.scale_columns(
                    result,
                    clean_ops["scale"]["columns"],
                    clean_ops["scale"]["method"],
                )

            # Store result
            st.session_state.clean_df = result
            st.session_state.column_types = utils.detect_column_types(result)

            # Track history
            op_names = [k for k in clean_ops.keys()]
            st.session_state.cleaning_history.append({
                "operations": op_names,
                "rows_before": len(df),
                "rows_after": len(result),
                "cols_before": df.shape[1],
                "cols_after": result.shape[1],
            })

            st.success(
                f"✅ Cleaning applied! "
                f"Shape: {len(df):,}×{df.shape[1]} → {len(result):,}×{result.shape[1]}"
            )
            st.rerun()
        except Exception as exc:
            st.error(f"❌ Cleaning failed: {exc}")

    if reset_btn:
        st.session_state.clean_df = None
        st.session_state.column_types = utils.detect_column_types(st.session_state.raw_df)
        st.session_state.cleaning_history = []
        st.success("🔄 Reset to the original dataset.")
        st.rerun()

    # --- Show current state -------------------------------------------
    if st.session_state.clean_df is not None:
        st.info(
            f"🧪 Currently viewing the **cleaned** dataset "
            f"({len(st.session_state.clean_df):,} rows). "
            f"Use 'Reset to Original' to revert."
        )

    # --- Cleaning history ---------------------------------------------
    if st.session_state.cleaning_history:
        with st.expander("📜 Cleaning History", expanded=False):
            hist_df = pd.DataFrame(st.session_state.cleaning_history)
            st.dataframe(hist_df, use_container_width=True, hide_index=True)


# ======================================================================
# 8. AUTO VISUALIZATION SECTION
# ======================================================================

def render_auto_visualization(df: pd.DataFrame, types: Dict[str, List[str]]) -> None:
    """Render the automatic visualization gallery."""
    st.subheader("📊 Automatic Visualization")
    st.caption("All charts are generated automatically — no configuration needed.")

    numeric_cols = types.get(config.NUMERICAL_TYPE, [])
    categorical_cols = types.get(config.CATEGORICAL_TYPE, []) + types.get(config.BOOLEAN_TYPE, [])
    datetime_cols = types.get(config.DATETIME_TYPE, [])

    # Theme selector
    theme = st.selectbox(
        "🎨 Chart Theme",
        config.PLOTLY_TEMPLATES,
        index=config.PLOTLY_TEMPLATES.index(config.DEFAULT_TEMPLATE),
    )

    if df.empty:
        st.warning("The dataset is empty.")
        return

    # ------------------------------------------------------------------
    # Section 1: Numeric Distributions
    # ------------------------------------------------------------------
    if numeric_cols:
        st.markdown("### 🔢 Numeric Distributions")
        for col in numeric_cols[:6]:
            with st.expander(f"📈 {col} — Distribution", expanded=False):
                c1, c2 = st.columns(2)
                with c1:
                    try:
                        fig_hist = visualization.histogram_chart(df, col, template=theme)
                        st.plotly_chart(fig_hist, use_container_width=True, config=utils.get_plotly_config())
                    except Exception as exc:
                        st.error(f"Histogram failed: {exc}")
                with c2:
                    try:
                        fig_kde = visualization.kde_chart(df, col, template=theme)
                        st.plotly_chart(fig_kde, use_container_width=True, config=utils.get_plotly_config())
                    except Exception as exc:
                        st.error(f"KDE failed: {exc}")

    # ------------------------------------------------------------------
    # Section 2: Categorical Distributions
    # ------------------------------------------------------------------
    if categorical_cols:
        st.markdown("### 🏷️ Categorical Distributions")
        for col in categorical_cols[:6]:
            with st.expander(f"📊 {col} — Frequency", expanded=False):
                c1, c2 = st.columns(2)
                with c1:
                    try:
                        fig_count = visualization.count_plot(df, col, template=theme)
                        st.plotly_chart(fig_count, use_container_width=True, config=utils.get_plotly_config())
                    except Exception as exc:
                        st.error(f"Count plot failed: {exc}")
                with c2:
                    try:
                        fig_pie = visualization.pie_chart(df, col, template=theme)
                        st.plotly_chart(fig_pie, use_container_width=True, config=utils.get_plotly_config())
                    except Exception as exc:
                        st.error(f"Pie chart failed: {exc}")

    # ------------------------------------------------------------------
    # Section 3: Correlations
    # ------------------------------------------------------------------
    if len(numeric_cols) >= 2:
        st.markdown("### 🔗 Correlations")
        c1, c2 = st.columns([1.2, 1])
        with c1:
            try:
                fig_corr = visualization.correlation_heatmap(df, template=theme)
                st.plotly_chart(fig_corr, use_container_width=True, config=utils.get_plotly_config())
            except Exception as exc:
                st.error(f"Correlation heatmap failed: {exc}")
        with c2:
            try:
                fig_pair = visualization.pair_plot(df, numeric_cols, max_cols=4, template=theme)
                st.plotly_chart(fig_pair, use_container_width=True, config=utils.get_plotly_config())
            except Exception as exc:
                st.error(f"Pair plot failed: {exc}")

    # ------------------------------------------------------------------
    # Section 4: Box / Violin / Strip
    # ------------------------------------------------------------------
    if numeric_cols:
        st.markdown("### 📦 Distribution Comparison")
        with st.expander("Box / Violin / Strip Plots", expanded=False):
            y_col = st.selectbox("Numeric column", numeric_cols, key="auto_box_y", index=0)
            x_col = st.selectbox(
                "Group by (optional)",
                [""] + categorical_cols,
                key="auto_box_x",
                index=0 if not categorical_cols else 1,
            )
            x_sel = x_col if x_col else None

            c1, c2, c3 = st.columns(3)
            with c1:
                try:
                    fig_box = visualization.box_plot(df, y_col, x_col=x_sel, template=theme)
                    st.plotly_chart(fig_box, use_container_width=True, config=utils.get_plotly_config())
                except Exception as exc:
                    st.error(f"Box plot failed: {exc}")
            with c2:
                try:
                    fig_violin = visualization.violin_plot(df, y_col, x_col=x_sel, template=theme)
                    st.plotly_chart(fig_violin, use_container_width=True, config=utils.get_plotly_config())
                except Exception as exc:
                    st.error(f"Violin plot failed: {exc}")
            with c3:
                try:
                    fig_strip = visualization.strip_plot(df, y_col, x_col=x_sel, template=theme)
                    st.plotly_chart(fig_strip, use_container_width=True, config=utils.get_plotly_config())
                except Exception as exc:
                    st.error(f"Strip plot failed: {exc}")

    # ------------------------------------------------------------------
    # Section 5: Matrix & Missing
    # ------------------------------------------------------------------
    st.markdown("### 🗺️ Overview Matrices")
    c1, c2 = st.columns(2)
    with c1:
        try:
            fig_dist_matrix = visualization.distribution_matrix(df, numeric_cols, template=theme)
            st.plotly_chart(fig_dist_matrix, use_container_width=True, config=utils.get_plotly_config())
        except Exception as exc:
            st.error(f"Distribution matrix failed: {exc}")
    with c2:
        try:
            fig_missing = visualization.missing_value_heatmap(df, template=theme)
            st.plotly_chart(fig_missing, use_container_width=True, config=utils.get_plotly_config())
        except Exception as exc:
            st.error(f"Missing heatmap failed: {exc}")

    # ------------------------------------------------------------------
    # Section 6: Category Frequency
    # ------------------------------------------------------------------
    if categorical_cols:
        st.markdown("### 🏆 Category Frequency Summary")
        try:
            fig_cat_freq = visualization.category_frequency_chart(df, categorical_cols, template=theme)
            st.plotly_chart(fig_cat_freq, use_container_width=True, config=utils.get_plotly_config())
        except Exception as exc:
            st.error(f"Category frequency chart failed: {exc}")

    # ------------------------------------------------------------------
    # Section 7: Time Series
    # ------------------------------------------------------------------
    if datetime_cols and numeric_cols:
        st.markdown("### 📅 Time Series")
        with st.expander("Line Charts Over Time", expanded=False):
            dt_col = st.selectbox("Date column", datetime_cols, key="auto_dt_col")
            ts_y_col = st.selectbox("Numeric column", numeric_cols, key="auto_ts_y")
            try:
                fig_line = visualization.line_chart(df, dt_col, ts_y_col, template=theme)
                st.plotly_chart(fig_line, use_container_width=True, config=utils.get_plotly_config())
            except Exception as exc:
                st.error(f"Line chart failed: {exc}")

    # ------------------------------------------------------------------
    # Section 8: Scatter / Bubble
    # ------------------------------------------------------------------
    if len(numeric_cols) >= 2:
        st.markdown("### 🌐 Relationships")
        with st.expander("Scatter / Bubble Plots", expanded=False):
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                sx_col = st.selectbox("X-axis", numeric_cols, key="auto_sx", index=0)
            with c2:
                sy_col = st.selectbox("Y-axis", numeric_cols, key="auto_sy", index=min(1, len(numeric_cols) - 1))
            with c3:
                scolor_col = st.selectbox("Color (optional)", [""] + categorical_cols, key="auto_scolor", index=0)
            with c4:
                ssize_col = st.selectbox("Size (optional)", [""] + numeric_cols, key="auto_ssize", index=0)

            scolor = scolor_col if scolor_col else None
            ssize = ssize_col if ssize_col else None

            c1, c2 = st.columns(2)
            with c1:
                try:
                    fig_scatter = visualization.scatter_plot(
                        df, sx_col, sy_col, color_col=scolor, size_col=ssize, template=theme
                    )
                    st.plotly_chart(fig_scatter, use_container_width=True, config=utils.get_plotly_config())
                except Exception as exc:
                    st.error(f"Scatter plot failed: {exc}")
            with c2:
                if ssize is not None:
                    try:
                        fig_bubble = visualization.bubble_chart(
                            df, sx_col, sy_col, ssize, color_col=scolor, template=theme
                        )
                        st.plotly_chart(fig_bubble, use_container_width=True, config=utils.get_plotly_config())
                    except Exception as exc:
                        st.error(f"Bubble chart failed: {exc}")

    st.divider()
    st.info(
        f"💡 **Tip:** Head to the **Custom Visualization** section to build "
        f"your own charts with full control over axes and styling."
    )


# ======================================================================
# 9. CUSTOM VISUALIZATION SECTION
# ======================================================================

def render_custom_visualization(df: pd.DataFrame, types: Dict[str, List[str]]) -> None:
    """Render the interactive custom-visualization builder."""
    st.subheader("🎨 Custom Visualization Builder")
    st.caption("Build any chart with full control over axes, color, size and theme.")

    all_cols = df.columns.tolist()
    numeric_cols = types.get(config.NUMERICAL_TYPE, [])
    categorical_cols = types.get(config.CATEGORICAL_TYPE, []) + types.get(config.BOOLEAN_TYPE, [])

    # Chart type grid
    chart_types = [
        "Histogram",
        "KDE Distribution",
        "Bar Chart",
        "Pie Chart",
        "Line Chart",
        "Scatter Plot",
        "Bubble Chart",
        "Box Plot",
        "Violin Plot",
        "Strip Plot",
        "Count Plot",
        "Correlation Heatmap",
        "Pair Plot",
        "Distribution Matrix",
        "Category Frequency",
    ]

    c1, c2 = st.columns([1.3, 1])
    with c1:
        chart_type = st.selectbox("📈 Chart Type", chart_types)

        # Dynamic field requirements
        needs_y = chart_type in ["Line Chart", "Scatter Plot", "Bubble Chart", "Box Plot", "Violin Plot", "Strip Plot", "Bar Chart"]
        needs_count = chart_type in ["Bar Chart"]
        needs_color = chart_type in ["Line Chart", "Scatter Plot", "Bubble Chart", "Box Plot", "Violin Plot", "Strip Plot"]
        needs_size = chart_type in ["Bubble Chart"]
        needs_numeric = chart_type in ["Histogram", "KDE Distribution", "Box Plot", "Violin Plot", "Strip Plot", "Scatter Plot", "Bubble Chart", "Line Chart"]
        needs_cat = chart_type in ["Pie Chart", "Count Plot", "Category Frequency", "Bar Chart"]

        # Default X selector per type
        if needs_numeric:
            x_options = numeric_cols or all_cols
        elif needs_cat:
            x_options = categorical_cols or all_cols
        else:
            x_options = all_cols

        x_col = st.selectbox("X-axis / Main column", x_options, key="custom_x")

        y_col = None
        if needs_y:
            if chart_type == "Bar Chart":
                y_options = [""] + numeric_cols
                y_label = "Y-axis (aggregate, optional)"
            else:
                y_options = numeric_cols or all_cols
                y_label = "Y-axis"
            y_sel = st.selectbox(y_label, y_options, key="custom_y")
            y_col = y_sel if y_sel else None

        color_col = None
        if needs_color:
            color_sel = st.selectbox(
                "🎨 Color by (optional)",
                [""] + categorical_cols,
                key="custom_color",
            )
            color_col = color_sel if color_sel else None

        size_col = None
        if needs_size:
            size_sel = st.selectbox(
                "⚪ Size by",
                numeric_cols or all_cols,
                key="custom_size",
            )
            size_col = size_sel

        aggregation = "count"
        if chart_type == "Bar Chart":
            aggregation = st.selectbox(
                "Aggregation",
                ["count", "mean", "median", "sum", "min", "max"],
                key="custom_agg",
            )

    with c2:
        st.markdown("#### 🎨 Style Settings")
        theme = st.selectbox(
            "Theme",
            config.PLOTLY_TEMPLATES,
            index=config.PLOTLY_TEMPLATES.index(config.DEFAULT_TEMPLATE),
            key="custom_theme",
        )
        show_grid = st.toggle("Show grid", value=True, key="custom_grid")
        height_val = st.slider("Chart height (px)", 300, 900, 500, step=50, key="custom_height")

        st.divider()
        st.caption("Charts render live as you change settings.")

    # Generate chart
    st.divider()
    try:
        fig = visualization.build_custom_chart(
            df,
            chart_type,
            x_col,
            y_col=y_col,
            color_col=color_col,
            size_col=size_col,
            aggregation=aggregation,
            template=theme,
        )

        # Apply custom height / grid
        fig.update_layout(height=height_val)
        if not show_grid:
            fig.update_xaxes(showgrid=False)
            fig.update_yaxes(showgrid=False)

        st.plotly_chart(
            fig,
            use_container_width=True,
            config=utils.get_plotly_config(),
        )

        # Download buttons for this chart
        c1, c2, c3 = st.columns(3)
        with c1:
            png_bytes = utils.figure_to_png_bytes(fig)
            if png_bytes:
                st.download_button(
                    "⬇️ Download PNG",
                    data=png_bytes,
                    file_name=f"chart_{chart_type.lower().replace(' ', '_')}.png",
                    mime="image/png",
                    use_container_width=True,
                )
            else:
                st.caption("PNG export unavailable (kaleido not installed)")
        with c2:
            html_bytes = utils.figure_to_html_bytes(fig)
            st.download_button(
                "⬇️ Download HTML",
                data=html_bytes,
                file_name=f"chart_{chart_type.lower().replace(' ', '_')}.html",
                mime="text/html",
                use_container_width=True,
            )
        with c3:
            st.caption("")
            st.caption("Use the Plotly toolbar for zoom / pan / screenshot.")

    except ValueError as exc:
        st.warning(f"⚠️ {exc}")
    except Exception as exc:
        st.error(f"❌ Chart generation failed: {exc}")


# ======================================================================
# 10. AI INSIGHTS SECTION
# ======================================================================

def render_insights_section(df: pd.DataFrame) -> None:
    """Render the AI-generated insight cards."""
    st.subheader("🧠 AI Insights")
    st.caption(
        "Automatically generated insights based on statistical analysis of your dataset."
    )

    with st.spinner("Analyzing your dataset..."):
        insight_list = insights.generate_insights(df)

    if not insight_list:
        st.warning("No insights could be generated for this dataset.")
        return

    # Severity summary chips
    severity_counts: Dict[str, int] = {}
    for ins in insight_list:
        sev = ins.get("severity", "info")
        severity_counts[sev] = severity_counts.get(sev, 0) + 1

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("✅ Success", severity_counts.get("success", 0))
    c2.metric("ℹ️ Info", severity_counts.get("info", 0))
    c3.metric("⚠️ Warnings", severity_counts.get("warning", 0))
    c4.metric("🚨 Critical", severity_counts.get("critical", 0))

    st.divider()

    # Group by category for better readability
    from collections import OrderedDict

    grouped: Dict[str, List[Dict[str, str]]] = OrderedDict()
    for ins in insight_list:
        cat = ins.get("category", "Other")
        grouped.setdefault(cat, []).append(ins)

    # Render each category as a section
    for category, items in grouped.items():
        st.markdown(f"### {items[0].get('icon', '💡')} {category}")
        for ins in items:
            render_insight_card(ins)

    st.divider()
    st.info(
        "💡 **How insights are generated:** correlations (Pearson), skewness, "
        "outliers (IQR method), class imbalance, cardinality checks, and "
        "missing-value analysis — all computed automatically from your data."
    )


# ======================================================================
# 11. DOWNLOADS SECTION
# ======================================================================

def render_downloads_section(df: pd.DataFrame) -> None:
    """Render the download centre."""
    st.subheader("⬇️ Download Centre")
    st.caption("Export your cleaned dataset, charts, or a full professional report.")

    # ---------- Data downloads ----------------------------------------
    st.markdown("### 📄 Cleaned Dataset")
    c1, c2 = st.columns(2)

    base_name = st.session_state.loaded_file_name or "dataset"
    clean_stem = base_name.rsplit(".", 1)[0] if "." in base_name else base_name

    with c1:
        csv_bytes = utils.dataframe_to_csv_bytes(df)
        st.download_button(
            "⬇️ Download CSV",
            data=csv_bytes,
            file_name=f"{clean_stem}_cleaned.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with c2:
        excel_bytes = utils.dataframe_to_excel_bytes(df)
        st.download_button(
            "⬇️ Download Excel (XLSX)",
            data=excel_bytes,
            file_name=f"{clean_stem}_cleaned.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    # ---------- Report download ---------------------------------------
    st.divider()
    st.markdown("### 📑 Professional HTML Report")
    st.caption(
        "A self-contained HTML report with dataset summary, AI insights, "
        "embedded charts and statistics — perfect for sharing."
    )

    with st.spinner("Generating report... (this may take a moment)"):
        report_html = report_generator.generate_html_report(df)
        report_bytes = report_html.encode("utf-8")

    st.download_button(
        "📥 Download Full HTML Report",
        data=report_bytes,
        file_name=f"{clean_stem}_eda_report.html",
        mime="text/html",
        use_container_width=True,
    )

    # ---------- Chart download ----------------------------------------
    st.divider()
    st.markdown("### 📊 Export a Chart")
    st.caption("Pick any chart to download as PNG or interactive HTML.")

    # Reuse custom chart builder for chart export
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "bool", "category"]).columns.tolist()

    chart_options = [
        "Histogram",
        "KDE Distribution",
        "Bar Chart",
        "Pie Chart",
        "Scatter Plot",
        "Bubble Chart",
        "Box Plot",
        "Violin Plot",
        "Strip Plot",
        "Count Plot",
        "Correlation Heatmap",
        "Pair Plot",
        "Distribution Matrix",
        "Category Frequency",
    ]
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        dl_chart_type = st.selectbox("Chart type", chart_options, key="dl_chart_type")
    with c2:
        dl_x_col = st.selectbox(
            "X-axis / Main column",
            df.columns.tolist(),
            key="dl_x_col",
        )
    with c3:
        dl_y_col = st.selectbox(
            "Y-axis (optional)",
            [""] + df.columns.tolist(),
            key="dl_y_col",
        )

    try:
        export_fig = visualization.build_custom_chart(
            df,
            dl_chart_type,
            dl_x_col,
            y_col=dl_y_col if dl_y_col else None,
        )
        st.plotly_chart(
            export_fig,
            use_container_width=True,
            config=utils.get_plotly_config(),
        )

        c1, c2 = st.columns(2)
        with c1:
            png_bytes = utils.figure_to_png_bytes(export_fig)
            if png_bytes:
                st.download_button(
                    "⬇️ Download PNG",
                    data=png_bytes,
                    file_name=f"export_{dl_chart_type.lower().replace(' ', '_')}.png",
                    mime="image/png",
                    use_container_width=True,
                )
            else:
                st.caption("PNG export unavailable (kaleido not installed)")
        with c2:
            html_bytes = utils.figure_to_html_bytes(export_fig)
            st.download_button(
                "⬇️ Download Interactive HTML",
                data=html_bytes,
                file_name=f"export_{dl_chart_type.lower().replace(' ', '_')}.html",
                mime="text/html",
                use_container_width=True,
            )
    except Exception as exc:
        st.warning(f"⚠️ Could not build chart: {exc}")


# ======================================================================
# 12. MAIN APP
# ======================================================================

def main() -> None:
    """Application entry point."""
    # Render sidebar and get the active section
    render_sidebar()

    # Get current dataframe
    df = get_active_df()

    # --- Route to sections --------------------------------------------
    section = st.session_state.active_section

    if section == "Upload Data":
        render_upload_section()
        return

    # All other sections require data
    if df is None or df.empty:
        st.warning("👈 Please upload a dataset first using the **Upload Data** section.")
        return

    # Refresh column types if absent
    if st.session_state.column_types is None:
        st.session_state.column_types = utils.detect_column_types(df)

    types = st.session_state.column_types

    # Route to the selected section
    if section == "Dataset Summary":
        render_summary_section(df, types)
    elif section == "Data Cleaning":
        render_cleaning_section(df, types)
    elif section == "Auto Visualization":
        render_auto_visualization(df, types)
    elif section == "Custom Visualization":
        render_custom_visualization(df, types)
    elif section == "AI Insights":
        render_insights_section(df)
    elif section == "Downloads":
        render_downloads_section(df)
    else:
        render_upload_section()


if __name__ == "__main__":
    main()