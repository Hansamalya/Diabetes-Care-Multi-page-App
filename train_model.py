"""Train and save the Diabetes Care StandardScaler + linear SVC pipeline."""
from pathlib import Path
import pickle

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "diabetes-_1_.csv"
MODEL_PATH = ROOT / "trained_model.sav"
FEATURES = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age",
]
TARGET = "Outcome"


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError("Place diabetes-_1_.csv in the project root before training.")
    data = pd.read_csv(DATA_PATH)
    missing = [column for column in FEATURES + [TARGET] if column not in data.columns]
    if missing:
        raise ValueError(f"Dataset is missing columns: {missing}")

    x_train, x_test, y_train, y_test = train_test_split(
        data[FEATURES], data[TARGET], test_size=0.2, stratify=data[TARGET], random_state=2
    )
    evaluation_model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", SVC(kernel="linear")),
    ])
    evaluation_model.fit(x_train, y_train)
    predicted = evaluation_model.predict(x_test)
    print(f"Hold-out accuracy: {accuracy_score(y_test, predicted):.4f}")

    # Refit on all available records for the saved application model.
    final_model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", SVC(kernel="linear")),
    ])
    final_model.fit(data[FEATURES], data[TARGET])
    with MODEL_PATH.open("wb") as file:
        pickle.dump(final_model, file)
    print(f"Saved compatible model pipeline to: {MODEL_PATH}")


if __name__ == "__main__":
    main()
