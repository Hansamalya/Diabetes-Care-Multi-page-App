import streamlit as st

from app_utils import FEATURE_COLUMNS, TARGET_COLUMN, apply_theme, load_dataset, load_model, page_header

st.set_page_config(page_title="Model & Dataset | Diabetes Care", page_icon="📊", layout="wide")
apply_theme()
page_header("Model & Dataset", "Explore the dataset structure and how predictions are generated.")

st.image(
    "https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=1400&q=85",
    caption="Medical research and data-informed care · Unsplash",
    use_container_width=True,
)

try:
    data = load_dataset()
    m1, m2, m3 = st.columns(3)
    m1.metric("Records", f"{len(data):,}")
    m2.metric("Input features", len(FEATURE_COLUMNS))
    m3.metric("Target column", TARGET_COLUMN)

    st.markdown("### Dataset preview")
    st.dataframe(data.head(12), use_container_width=True, hide_index=True)

    st.markdown("### Target distribution")
    counts = data[TARGET_COLUMN].value_counts().sort_index()
    counts.index = [f"Class {value}" for value in counts.index]
    st.bar_chart(counts)

    with st.expander("Show feature names and order"):
        st.dataframe(
            {"Position": list(range(1, len(FEATURE_COLUMNS) + 1)), "Feature": FEATURE_COLUMNS},
            use_container_width=True,
            hide_index=True,
        )
    st.caption("The dataset target column is Outcome. The app sends the eight feature columns in their listed order.")
except Exception as exc:
    st.error(f"Dataset could not be loaded: {exc}")

st.markdown("### Model pipeline")
st.write(
    "The application uses a scikit-learn Pipeline containing StandardScaler followed "
    "by a linear-kernel Support Vector Classifier (SVC). This ensures the same scaling "
    "transformation is applied during training and prediction."
)
try:
    model, status = load_model()
    st.success(status)
except Exception as exc:
    st.error(f"Model status: {exc}")

st.info("The original notebook scaled the full dataset before splitting it. This app uses a pipeline so scaling is fitted as part of model training and reused consistently at prediction time.")
