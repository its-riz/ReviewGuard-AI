
import joblib
import pandas as pd

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_ROOT / "models" / "reviewguard_pipeline.joblib"

# Load the saved model artifact
artifact = joblib.load(MODEL_PATH)

model_pipeline = artifact["pipeline"]
threshold = artifact.get("threshold", 0.5)


def predict_reviews(reviews):
    """
    Predict whether reviews are likely honest
    or potentially deceptive.
    """

    if isinstance(reviews, str):
        reviews = [reviews]

    if not reviews:
        return pd.DataFrame(
            columns=[
                "review_text",
                "prediction",
                "predicted_label"
            ]
        )

    cleaned_reviews = [
        str(review).strip().lower()
        for review in reviews
    ]

    if hasattr(model_pipeline, "predict_proba"):
        scores = model_pipeline.predict_proba(cleaned_reviews)[:, 1]
        predictions = (scores >= threshold).astype(int)
    else:
        predictions = model_pipeline.predict(cleaned_reviews)

    label_mapping = {
        0: "Likely Honest",
        1: "Potentially Deceptive"
    }

    return pd.DataFrame({
        "review_text": reviews,
        "prediction": predictions,
        "predicted_label": [
            label_mapping[int(prediction)]
            for prediction in predictions
        ]
    })
