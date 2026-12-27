
import joblib
import pandas as pd

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    PROJECT_ROOT / "models" / "reviewguard_pipeline.pkl"
)

# Load the saved pipeline
model_pipeline = joblib.load(MODEL_PATH)


def predict_reviews(reviews):

    """
    Predict whether reviews are likely honest
    or potentially deceptive.

    Accepts a single review or a list of reviews.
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
