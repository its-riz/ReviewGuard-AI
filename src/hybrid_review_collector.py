import pandas as pd

from src.review_connectors import (
    load_reviews_from_csv,
    load_reviews_from_html
)

from src.amazon_connector import get_amazon_connector_status
from src.flipkart_connector import get_flipkart_connector_status


def get_connector_status(platform, product_url):
    """Choose the correct platform connector."""

    if platform == "Amazon":
        return get_amazon_connector_status(product_url)

    if platform == "Flipkart":
        return get_flipkart_connector_status(product_url)

    return {
        "platform": platform,
        "product_id": None,
        "live_collection_available": False,
        "message": "No platform connector is configured."
    }


def collect_uploaded_reviews(uploaded_files):
    """Combine multiple authorised CSV and HTML review files."""

    if not uploaded_files:
        raise ValueError("Please upload at least one review file.")

    collected = []

    for uploaded_file in uploaded_files:

        filename = uploaded_file.name.lower()

        if filename.endswith(".csv"):
            df = load_reviews_from_csv(uploaded_file)

        elif filename.endswith((".html", ".htm")):
            df = load_reviews_from_html(uploaded_file)

        else:
            continue

        df["source_file"] = uploaded_file.name
        collected.append(df)

    if not collected:
        raise ValueError(
            "No supported CSV or HTML review files were provided."
        )

    combined = pd.concat(
        collected,
        ignore_index=True,
        sort=False
    )

    combined["review_text"] = (
        combined["review_text"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    combined = combined[
        combined["review_text"] != ""
    ].copy()

    if combined.empty:
        raise ValueError("No usable reviews were collected.")

    # Remove exact duplicate review text while retaining the first record.
    before = len(combined)

    combined = combined.drop_duplicates(
        subset=["review_text"],
        keep="first"
    )

    duplicates_removed = before - len(combined)

    combined = combined.reset_index(drop=True)

    return combined, {
        "total_files": len(uploaded_files),
        "reviews_before_deduplication": before,
        "reviews_after_deduplication": len(combined),
        "duplicates_removed": duplicates_removed
    }