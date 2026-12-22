import streamlit as st

from app_utils import apply_theme, load_dataset, load_hero_svg, page_header

st.set_page_config(
    page_title="Diabetes Care | Prediction Studio",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

with st.sidebar:
    st.markdown("## 🩺 Diabetes Care")
    st.caption("Machine learning · Health analytics")
    st.divider()
    st.caption("Use the page links above to explore the application.")
    st.caption("Educational demonstration only — not a diagnostic tool.")

page_header(
    "Understand risk. Support better conversations.",
    "An interactive machine-learning project for exploring diabetes-related health indicators.",
)

left, right = st.columns([1.05, 1], vertical_alignment="center")
with left:
    st.markdown("### Welcome to Diabetes Care")
    st.write(
        "Explore the dataset, try the prediction workflow, and learn how the model "
        "uses eight input features. The app is designed as a student project and "
        "learning demonstration."
    )
    st.markdown(
        '<div class="dc-panel"><b>Explore the application</b><br><br>'
        '① Risk Prediction — enter model features and view its classification<br>'
        '② About Diabetes — read general educational information<br>'
        '③ Model & Dataset — inspect the data and model setup</div>',
        unsafe_allow_html=True,
    )
    try:
        data = load_dataset()
        a, b = st.columns(2)
        a.metric("Dataset records", f"{len(data):,}")
        b.metric("Model features", "8")
    except Exception as exc:
        st.warning(f"Dataset status: {exc}")
with right:
    st.image(
        "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=1400&q=85",
        caption="Healthcare professionals and patient care · Unsplash",
        use_container_width=True,
    )
    svg = load_hero_svg()
    if svg:
        st.markdown(svg, unsafe_allow_html=True)

st.markdown("### Your project workspace")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown('<div class="dc-panel"><h3>01 · Explore</h3><p class="dc-muted">Start with the project overview and dataset.</p></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="dc-panel"><h3>02 · Predict</h3><p class="dc-muted">Try the eight-feature classification form.</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="dc-panel"><h3>03 · Understand</h3><p class="dc-muted">Review the pipeline and its limitations.</p></div>', unsafe_allow_html=True)

st.info(
    "Important: this application is for educational use only. Its output is not a "
    "medical diagnosis and should not be used to make healthcare decisions."
)
