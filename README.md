# Diabetes Care — Multi-page Streamlit Application

A student machine-learning project that demonstrates diabetes outcome classification using a **linear Support Vector Machine (SVM)**. The application provides an interactive prediction form and educational information about the dataset and model.

<p align="center">
  <img src="assets/healthcare_hero.svg" alt="Diabetes Care healthcare illustration" width="220" />
</p>

## Application pages

| Page | Description |
|---|---|
| **Overview** | Project introduction and navigation to the main features. |
| **Risk Prediction** | Enter the eight model features and view the model's classification. |
| **About Diabetes** | General educational information about diabetes and related health indicators. |
| **Model & Dataset** | Explore the dataset, feature order, target information, and model status. |

The application uses a consistent healthcare-inspired design. The small illustration above is included in the repository at `assets/healthcare_hero.svg`; other page visuals are loaded from Unsplash where configured. An internet connection is required for remote photographs.

## Project structure

```text
Diabetes-prediction/
├── streamlit_app.py
├── app_utils.py
├── train_model.py
├── requirements.txt
├── README.md
├── diabetes-_1_.csv
├── trained_model.sav       # generated model artifact (optional before first run)
├── assets/
│   └── healthcare_hero.svg
└── pages/
    ├── 1_Risk_Prediction.py
    ├── 2_About_Diabetes.py
    └── 3_Model_and_Dataset.py
```

## Installation and local setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Hansamalya/Diabetes-prediction.git
   cd Diabetes-prediction
   ```

2. (Recommended) Create and activate a virtual environment.

   **Windows:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. If the model file is not present, train the model using the repository dataset:

   ```bash
   python train_model.py
   ```

5. Launch the application:

   ```bash
   streamlit run streamlit_app.py
   ```

Streamlit will display a local URL in the terminal. Open that URL in your browser.

## Deploy on Streamlit Community Cloud

1. Push the project files to your GitHub repository.
2. In Streamlit Community Cloud, create a new app and select the repository and branch.
3. Set `streamlit_app.py` as the main file.
4. Deploy the app. Keep `requirements.txt` and the dataset CSV in the repository so the app can install dependencies and access its data.

## Model details

The training workflow uses a scikit-learn pipeline containing:

- `StandardScaler` for feature scaling.
- `SVC(kernel="linear")` for classification.

Using the same pipeline for training and prediction helps ensure that input features are scaled consistently. The expected feature order is:

1. Pregnancies
2. Glucose
3. Blood Pressure
4. Skin Thickness
5. Insulin
6. BMI
7. Diabetes Pedigree Function
8. Age

## Image credits

The local healthcare illustration is stored in `assets/healthcare_hero.svg`. Any remote photographs used by the app are loaded from [Unsplash](https://unsplash.com/). Check the applicable image page and license terms before reusing or redistributing those photographs.

## Disclaimer

**This project is for educational and demonstration purposes only.** Its output is a machine-learning classification, not a medical diagnosis. Do not use the application to make healthcare or treatment decisions. Consult a qualified healthcare professional for medical advice and testing.
