import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "models" / "best_model.pkl")


def predict_marks(student_data):
    student_df = pd.DataFrame([student_data])

    prediction = model.predict(student_df)

    return float(prediction[0])