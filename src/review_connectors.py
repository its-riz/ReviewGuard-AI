import pandas as pd

from src.html_review_parser import parse_html_reviews


REQUIRED_COLUMNS = ["review_text"]


def validate_review_data(df):
    """Check and standardise collected review data."""

    if "review_text" not in df.columns:
        raise ValueError(
            "Review data must contain a review_text column."
        )

    df = df.copy()

    df["review_text"] = (
        df["review_text"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    df = df[df["review_text"] != ""]

    if df.empty:
        raise ValueError("No usable reviews were found.")

    return df.reset_index(drop=True)


def load_reviews_from_csv(uploaded_file):
    """Load reviews from a CSV file."""

    try:
        df = pd.read_csv(uploaded_file)
        df = validate_review_data(df)
        df["source"] = "CSV"
        return df

    except Exception as error:
        raise ValueError(f"CSV loading failed: {error}")


def load_reviews_from_html(uploaded_file):
    """Parse reviews from an authorised HTML file."""

    try:
        html = uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

        reviews = parse_html_reviews(html)

        df = pd.DataFrame(reviews)
        df = validate_review_data(df)

        return df

    except Exception as error:
        raise ValueError(f"HTML parsing failed: {error}")


def collect_platform_reviews(platform, product_url):
    """
    Placeholder for future authorised platform integrations.

    Do not use this function to bypass website restrictions.
    """

    supported_connectors = {
        "Amazon": False,
        "Flipkart": False,
        "Myntra": False,
        "Croma": False
    }

    if platform not in supported_connectors:
        raise ValueError("Unsupported platform.")

    raise NotImplementedError(
        f"Automatic live review collection for {platform} "
        "is not configured. Use an authorised data provider, "
        "or upload review data in CSV or HTML format."
    )