import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import joblib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.url_handler import validate_url
from src.platform_detector import detect_platform
from src.hybrid_review_collector import (
    get_connector_status,
    collect_uploaded_reviews
)
from src.review_processors import predict_reviews


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ReviewGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ ReviewGuard AI")

st.subheader("Product Review Intelligence System")

st.write(
    "Collect available review data from supported sources, "
    "analyse potentially deceptive patterns and explore "
    "product-level review insights."
)


# --------------------------------------------------
# LOAD TRAINED MODEL
# --------------------------------------------------

MODEL_PATH = ROOT / "models" / "reviewguard_pipeline.joblib"


@st.cache_resource
def load_model():

    if not MODEL_PATH.exists():
        return None, None

    artifact = joblib.load(MODEL_PATH)

    if isinstance(artifact, dict):
        return (
            artifact.get("pipeline"),
            artifact.get("threshold")
        )

    return artifact, None


pipeline, threshold = load_model()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "analysis_results" not in st.session_state:
    st.session_state["analysis_results"] = None

if "collected_reviews" not in st.session_state:
    st.session_state["collected_reviews"] = None


# --------------------------------------------------
# 1. PRODUCT URL
# --------------------------------------------------

st.header("1. Product Identification")

product_url = st.text_input(
    "Enter your product URL",
    placeholder="https://www.amazon.in/dp/..."
)

if st.button("Validate Product"):

    valid, message = validate_url(product_url)

    if not valid:
        st.error(message)

        st.session_state.pop("valid_url", None)
        st.session_state.pop("platform", None)

    else:
        platform = detect_platform(product_url)

        if platform not in ("Amazon", "Flipkart"):
            st.error(
                "This version supports Amazon and Flipkart URLs."
            )

            st.session_state.pop("valid_url", None)
            st.session_state.pop("platform", None)

        else:
            try:
                connector_info = get_connector_status(
                    platform,
                    product_url.strip()
                )

                st.session_state["valid_url"] = product_url.strip()
                st.session_state["platform"] = platform
                st.session_state["connector_info"] = connector_info

                st.success("Product URL recognised!")

            except ValueError as error:
                st.error(str(error))


# --------------------------------------------------
# 2. PLATFORM INFORMATION
# --------------------------------------------------

if "connector_info" in st.session_state:

    st.header("2. Platform Information")

    info = st.session_state["connector_info"]

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Platform", info["platform"])

    with col2:
        st.metric(
            "Product Identifier",
            info["product_id"] or "Not detected"
        )

    st.info(info["message"])

    st.caption(
        "Live individual-review collection is not configured. "
        "Use authorised CSV or HTML review data below."
    )


# --------------------------------------------------
# 3. HYBRID REVIEW COLLECTION
# --------------------------------------------------

st.header("3. Hybrid Review Collection")

st.write(
    "Upload one or more authorised review-data files. "
    "ReviewGuard combines them into a common dataset."
)

uploaded_files = st.file_uploader(
    "Upload CSV or HTML files",
    type=["csv", "html", "htm"],
    accept_multiple_files=True
)

if st.button("Collect and Combine Reviews"):

    if "valid_url" not in st.session_state:
        st.error("Validate a product URL first.")

    elif not uploaded_files:
        st.error("Upload at least one review file.")

    else:
        try:
            combined_df, collection_info = (
                collect_uploaded_reviews(uploaded_files)
            )

            st.session_state["collected_reviews"] = combined_df
            st.session_state["collection_info"] = collection_info
            st.session_state["analysis_results"] = None

            st.success("Review collection completed!")

        except Exception as error:
            st.error(str(error))


# --------------------------------------------------
# 4. COLLECTION SUMMARY
# --------------------------------------------------

if st.session_state["collected_reviews"] is not None:

    reviews_df = st.session_state["collected_reviews"]
    info = st.session_state["collection_info"]

    st.header("4. Collection Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Files Processed",
        info["total_files"]
    )

    col2.metric(
        "Reviews Collected",
        info["reviews_before_deduplication"]
    )

    col3.metric(
        "Duplicates Removed",
        info["duplicates_removed"]
    )

    st.subheader("Collected Review Preview")

    st.dataframe(
        reviews_df.head(10),
        use_container_width=True
    )

    if st.button("Analyse Product Reviews"):

        if pipeline is None:
            st.error(
                "Trained model not found. "
                "Check the models folder."
            )

        else:
            try:
                results = predict_reviews(
                    reviews_df,
                    pipeline,
                    threshold
                )

                st.session_state["analysis_results"] = results

                st.success("Review analysis completed!")

            except Exception as error:
                st.error(str(error))


# --------------------------------------------------
# 5. INTERACTIVE DASHBOARD
# --------------------------------------------------

results = st.session_state["analysis_results"]

if results is not None:

    st.header("5. Product Review Intelligence Dashboard")

    total = len(results)

    deceptive = int(
        (results["prediction"] == 1).sum()
    )

    honest = int(
        (results["prediction"] == 0).sum()
    )

    deceptive_percentage = (
        deceptive / total * 100 if total else 0
    )

    # TOP METRICS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Reviews", total)

    col2.metric(
        "Potentially Deceptive",
        deceptive,
        f"{deceptive_percentage:.1f}% of reviews"
    )

    col3.metric("Likely Honest", honest)

    col4.metric(
        "Unique Review Texts",
        results["review_text"].nunique()
    )

    st.divider()

    # PREDICTION DISTRIBUTION

    st.subheader("Prediction Distribution")

    prediction_counts = (
        results["prediction_label"]
        .value_counts()
    )

    st.bar_chart(prediction_counts)

    # RATING ANALYSIS

    if "review_rating" in results.columns:

        st.subheader("Rating Distribution")

        ratings = pd.to_numeric(
            results["review_rating"],
            errors="coerce"
        ).dropna()

        if not ratings.empty:
            st.bar_chart(
                ratings.value_counts().sort_index()
            )

            st.metric(
                "Average Submitted Rating",
                f"{ratings.mean():.2f} / 5"
            )

        else:
            st.info("No usable rating information available.")

    # SOURCE ANALYSIS

    if "source" in results.columns:

        st.subheader("Review Data Sources")

        st.bar_chart(
            results["source"].value_counts()
        )

    # REVIEW SEARCH

    st.subheader("Individual Review Analysis")

    search = st.text_input(
        "Search review text",
        placeholder="Enter a keyword..."
    )

    filtered_results = results.copy()

    if search:
        filtered_results = filtered_results[
            filtered_results["review_text"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    category = st.selectbox(
        "Filter by prediction",
        [
            "All Reviews",
            "Potentially Deceptive",
            "Likely Honest"
        ]
    )

    if category != "All Reviews":

        filtered_results = filtered_results[
            filtered_results["prediction_label"] == category
        ]

    st.dataframe(
        filtered_results,
        use_container_width=True
    )

    # DOWNLOAD

    csv_data = results.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Complete Analysis",
        data=csv_data,
        file_name="reviewguard_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "Predictions indicate model-assessed review patterns, "
        "not verified proof of fake or genuine reviews. "
        "Results depend on the training data and its labels."
    )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("ReviewGuard AI")

st.sidebar.subheader("System Status")

if pipeline is not None:
    st.sidebar.success("ML pipeline loaded")
else:
    st.sidebar.error("ML pipeline unavailable")

st.sidebar.write(
    "**Supported platforms:** Amazon, Flipkart"
)

st.sidebar.write(
    "**Collection methods:** CSV, authorised HTML"
)

st.sidebar.write(
    "**Live review connectors:** Not configured"
)

st.sidebar.divider()

st.sidebar.caption(
    "ReviewGuard AI — Product Review Intelligence"
)