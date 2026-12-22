"""Shared helpers for the Diabetes Care Streamlit application."""
from pathlib import Path
import pickle

import pandas as pd
import streamlit as st
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "diabetes-_1_.csv"
MODEL_PATH = ROOT / "trained_model.sav"
FEATURE_COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
]
TARGET_COLUMN = "Outcome"


def apply_theme() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
        html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
        [data-testid="stAppViewContainer"] { background: #f4f8fb; }
        [data-testid="stSidebar"] { background: #102a43; }
        [data-testid="stSidebar"] * { color: #f4f8fb !important; }
        .dc-hero { background: linear-gradient(115deg,#102a43 0%,#176b87 62%,#2a9d8f 100%);
          padding: 2rem 2.2rem; border-radius: 22px; color: white; margin-bottom: 1.2rem;
          box-shadow: 0 12px 32px rgba(16,42,67,.12); }
        .dc-hero h1 { color: white; font-family: Manrope,sans-serif; font-size: 2.1rem; margin: 0 0 .45rem 0; }
        .dc-hero p { color: #e5f4f6; margin: 0; font-size: 1rem; }
        .dc-panel { background: white; border: 1px solid #e5edf3; border-radius: 18px;
          padding: 1.15rem 1.3rem; box-shadow: 0 5px 18px rgba(16,42,67,.045); }
        .dc-muted { color: #61758a; font-size: .9rem; }
        div.stButton > button[kind="primary"], button[kind="primaryFormSubmit"] {
          background: #087e8b; border: 0; border-radius: 10px; font-weight: 700; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="dc-hero"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def load_dataset() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            "diabetes-_1_.csv was not found. Keep the dataset in the same folder as streamlit_app.py."
        )
    df = pd.read_csv(DATA_PATH)
    required = FEATURE_COLUMNS + [TARGET_COLUMN]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")
    return df


@st.cache_resource(show_spinner="Preparing the machine-learning model...")
def load_model():
    """Load a saved sklearn Pipeline or train one from the repository CSV."""
    if MODEL_PATH.exists():
        with MODEL_PATH.open("rb") as model_file:
            saved_model = pickle.load(model_file)
        if not isinstance(saved_model, Pipeline):
            raise TypeError(
                "trained_model.sav must contain the complete StandardScaler + SVC pipeline. "
                "Run python train_model.py to create a compatible model file."
            )
        return saved_model, "Loaded trained_model.sav"

    data = load_dataset()
    model = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("classifier", SVC(kernel="linear")),
        ]
    )
    model.fit(data[FEATURE_COLUMNS], data[TARGET_COLUMN])
    return model, "Trained from diabetes-_1_.csv for this app session"


def load_hero_svg() -> str:
    svg_path = ROOT / "assets" / "healthcare_hero.svg"
    return svg_path.read_text(encoding="utf-8") if svg_path.exists() else ""
