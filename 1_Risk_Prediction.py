import streamlit as st

from app_utils import FEATURE_COLUMNS, apply_theme, load_model, page_header

st.set_page_config(page_title="Risk Prediction | Diabetes Care", page_icon="🧪", layout="wide")
apply_theme()
page_header("Risk Prediction", "Enter the eight numeric features in the same order used by the training dataset.")

with st.expander("About the measurements", expanded=False):
    st.image(
        "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=1200&q=85",
        caption="Healthcare context · Unsplash",
        use_container_width=True,
    )
    st.caption("Use values supplied for an educational demonstration only. Do not enter identifiable personal health information.")

try:
    model, model_status = load_model()
    st.caption(f"Model status: {model_status}")
except Exception as exc:
    model = None
    st.error(f"The model could not be prepared: {exc}")

with st.form("diabetes_prediction_form"):
    st.markdown("### Patient measurements")
    col1, col2 = st.columns(2)
    with col1:
        pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1, step=1)
        glucose = st.number_input("Glucose", min_value=0, max_value=300, value=110, step=1)
        blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=70, step=1)
        skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20, step=1)
    with col2:
        insulin = st.number_input("Insulin", min_value=0, max_value=1000, value=80, step=1)
        bmi = st.number_input("BMI", min_value=0.0, max_value=100.0, value=25.0, step=0.1)
        pedigree = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5, step=0.01)
        age = st.number_input("Age", min_value=1, max_value=120, value=30, step=1)
    submitted = st.form_submit_button("Run prediction", type="primary", use_container_width=True)

if submitted:
    if model is None:
        st.error("Prediction is unavailable until the dataset/model can be loaded.")
    else:
        values = [pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, pedigree, age]
        try:
            result = int(model.predict([values])[0])
            st.markdown("### Model classification")
            if result == 1:
                st.warning("The model assigned this input to **class 1** (the dataset's positive diabetes label).")
            else:
                st.success("The model assigned this input to **class 0** (the dataset's negative diabetes label).")
            st.caption("This is a model classification, not a clinical result. A qualified healthcare professional can advise on appropriate testing and interpretation.")
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")

st.markdown("---")
st.caption("Input order: " + " → ".join(FEATURE_COLUMNS))
st.info("The model is a learning demonstration. Do not use it to diagnose, treat, or rule out a health condition.")
