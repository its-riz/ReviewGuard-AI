# ReviewGuard AI

An AI-powered product review analysis system designed to identify potentially deceptive reviews using Natural Language Processing and Machine Learning.

## Project Overview

ReviewGuard AI aims to analyse product review text, identify suspicious linguistic patterns, and estimate whether a review resembles potentially deceptive or likely honest reviews.

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- NLTK
- TF-IDF
- Streamlit
- SHAP

## Project Pipeline

1. Dataset collection and exploration
2. Data cleaning and preprocessing
3. Text feature extraction using TF-IDF
4. Machine Learning model development
5. Model evaluation and comparison
6. Explainable AI integration
7. Interactive dashboard development

## Dataset

The project uses a public Amazon product reviews dataset. Dataset labels are reviewer-level weak labels and should not be interpreted as independent verification of individual reviews.

## Project Status

Currently under development. Initial data exploration, preprocessing and baseline Logistic Regression training have been completed.

## Future Improvements

- Compare multiple classification algorithms.
- Improve model evaluation and generalisation.
- Integrate explainable AI using SHAP.
- Develop an interactive Streamlit dashboard.
- Deploy a live demonstration.
