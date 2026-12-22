import streamlit as st

from app_utils import apply_theme, load_hero_svg, page_header

st.set_page_config(page_title="About Diabetes | Diabetes Care", page_icon="📘", layout="wide")
apply_theme()
page_header("About Diabetes", "A brief educational guide to diabetes and commonly monitored health indicators.")

left, right = st.columns([1, 1], vertical_alignment="center")
with left:
    st.markdown("### What is diabetes?")
    st.write(
        "Diabetes is a long-term health condition in which blood glucose levels are "
        "higher than usual. This can happen when the body does not make enough insulin "
        "or cannot use insulin effectively."
    )
    st.markdown("### Why are health indicators measured?")
    st.write(
        "Measurements such as blood glucose, blood pressure, and body mass index can "
        "form part of a broader health assessment. A clinician interprets them together "
        "with a person's history, symptoms, and appropriate laboratory tests."
    )
with right:
    st.image(
        "https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&w=1200&q=85",
        caption="Patient-centred healthcare · Unsplash",
        use_container_width=True,
    )
    svg = load_hero_svg()
    if svg:
        st.markdown(svg, unsafe_allow_html=True)

st.markdown("### Understanding everyday health checks")
image_cols = st.columns(2)
with image_cols[0]:
    st.image(
        "https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=1000&q=85",
        caption="Clinical assessment and health monitoring · Unsplash",
        use_container_width=True,
    )
with image_cols[1]:
    st.image(
        "https://images.unsplash.com/photo-1576091160550-2173dba999ef?auto=format&fit=crop&w=1000&q=85",
        caption="Healthcare discussion and support · Unsplash",
        use_container_width=True,
    )

st.markdown("### Concepts used in this project")
items = [
    ("Glucose", "A measurement related to the amount of sugar in the blood."),
    ("BMI", "A height-and-weight measure used as one part of population-level assessment."),
    ("Blood pressure", "A measure of the pressure of blood against artery walls."),
    ("Diabetes pedigree function", "A dataset feature intended to represent family-history information."),
]
cols = st.columns(2)
for index, (name, description) in enumerate(items):
    with cols[index % 2]:
        st.markdown(f'<div class="dc-panel"><b>{name}</b><p class="dc-muted">{description}</p></div>', unsafe_allow_html=True)
        st.write("")

st.warning(
    "This page is educational. The app cannot diagnose diabetes. For personal health "
    "questions, speak with a qualified healthcare professional."
)
