import pandas as pd


def prepare_reviews(df):

    if "review_text" not in df.columns:
        raise ValueError("Missing review_text column.")

    processed = df.copy()

    processed["review_text"] = (
        processed["review_text"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    processed = processed[
        processed["review_text"] != ""
    ].copy()

    return processed.reset_index(drop=True)


def predict_reviews(df, pipeline, threshold=None):

    processed = prepare_reviews(df)

    if processed.empty:
        raise ValueError("No valid review text to analyse.")

    texts = processed["review_text"]

    if threshold is not None and hasattr(pipeline, "predict_proba"):
        scores = pipeline.predict_proba(texts)[:, 1]
        predictions = (scores >= threshold).astype(int)

    elif threshold is not None and hasattr(pipeline, "decision_function"):
        scores = pipeline.decision_function(texts)
        predictions = (scores >= threshold).astype(int)

    else:
        predictions = pipeline.predict(texts)

        if hasattr(pipeline, "predict_proba"):
            scores = pipeline.predict_proba(texts)[:, 1]
        else:
            scores = None

    processed["prediction"] = predictions

    processed["prediction_label"] = processed[
        "prediction"
    ].map({
        0: "Likely Honest",
        1: "Potentially Deceptive"
    })

    if scores is not None:
        processed["model_score"] = scores

    return processed