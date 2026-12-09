import streamlit as st
import pandas as pd
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent

sys.path.insert(0, str(APP_DIR))

from utils.data_loader import load_canonical_data

st.set_page_config(
    page_title="UCL Match Intelligence 2026",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# NAVIGATION
# ------------------------------------------------------------

st.sidebar.title("UCL Intelligence")
st.sidebar.caption("Dashboard Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Overview",
        "Match Predictor",
        "Live Match Center",
        "Team Intelligence",
        "Player Analytics",
        "Weather & Stadium",
        "Data Explorer"
    ]
)

st.sidebar.divider()
st.sidebar.caption("UCL Match Intelligence 2026")
st.sidebar.caption("Historical coverage: 2010/11–2025/26")
st.sidebar.caption("2026/27: Provisional layer")

st.sidebar.divider()
author_photo = PROJECT_ROOT / "assets" / "washiul-istiak-hisham.jpg"
if author_photo.exists():
    st.sidebar.image(str(author_photo), width=140)

st.sidebar.caption("Project Author")
st.sidebar.markdown("**Washiul Istiak Hisham**  \nEEE, Bangladesh University of Engineering and Technology (BUET)")

# ------------------------------------------------------------
# OVERVIEW
# ------------------------------------------------------------

if page == "Overview":
    st.title("⚽ UCL Match Intelligence 2026")
    st.write(
        "A data-driven UEFA Champions League analytics platform."
    )

    try:
        df = load_canonical_data()

        c1, c2, c3 = st.columns(3)
        c1.metric("Historical Matches", f"{len(df):,}")
        c2.metric("Dataset Columns", len(df.columns))

        season_col = "season" if "season" in df.columns else None
        c3.metric(
            "Seasons",
            df[season_col].nunique() if season_col else "N/A"
        )

        st.subheader("Recent Historical Records")
        st.dataframe(df.tail(10), use_container_width=True)

    except Exception as e:
        st.error(f"Dataset loading failed: {e}")

    st.subheader("Platform Modules")
    st.markdown("""
    - **Match Predictor:** Saved historical ML models
    - **Live Match Center:** Live fixtures and scores (integration pending)
    - **Team Intelligence:** Team-level analytics
    - **Player Analytics:** StatsBomb open-data coverage
    - **Weather & Stadium:** Coverage-aware historical analysis
    - **Data Explorer:** Historical match dataset exploration
    """)

# ------------------------------------------------------------
# MATCH PREDICTOR
# ------------------------------------------------------------

elif page == "Match Predictor":
    st.switch_page("pages/1_Match_Predictor.py")
    st.stop()

# ------------------------------------------------------------
# OTHER MODULE PLACEHOLDERS
# ------------------------------------------------------------

else:
    st.title(page)

    descriptions = {
        "Live Match Center":
            "Live fixtures and scores integration is pending provider review.",
        "Team Intelligence":
            "Team performance and historical comparisons will be developed here.",
        "Player Analytics":
            "Player analytics are currently limited to nine StatsBomb UCL finals.",
        "Weather & Stadium":
            "Historical weather and stadium coverage-aware analysis.",
        "Data Explorer":
            "Explore the canonical historical UCL match dataset."
    }

    st.info(descriptions.get(page, "Module development pending."))

    if page == "Data Explorer":
        try:
            df = load_canonical_data()
            st.metric("Total Matches", f"{len(df):,}")
            st.dataframe(df, use_container_width=True)
        except Exception as e:
            st.error(f"Could not load dataset: {e}")
