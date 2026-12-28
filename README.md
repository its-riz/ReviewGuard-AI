# ReviewGuard AI 🛡️

### AI-Powered Product Review Intelligence System

ReviewGuard AI is a machine-learning-based product review analysis system designed to identify potentially deceptive reviews and help users understand patterns in customer feedback.

The project combines Natural Language Processing (NLP), machine learning, review data processing, and an interactive Streamlit dashboard to analyse product review datasets.

Rather than treating individual predictions as proof of fraud, ReviewGuard AI presents them as indicators that can support further investigation and informed decision-making.

---

## 🎯 Project Objectives

- Analyse product reviews using Natural Language Processing.
- Identify potentially deceptive and likely honest reviews.
- Process review data supplied through CSV and supported HTML files.
- Generate product-level review insights and visualisations.
- Build an interactive interface for exploring review analysis.
- Develop a modular architecture that can support additional authorised data sources in the future.

---

## ⚙️ Technologies Used

| Technology           | Purpose                 |
| -------------------- | ----------------------- |
| Python               | Core development        |
| Pandas & NumPy       | Data processing         |
| Scikit-learn         | Machine learning        |
| TF-IDF               | Text feature extraction |
| Logistic Regression  | Review classification   |
| BeautifulSoup        | HTML review parsing     |
| Joblib               | Model persistence       |
| Streamlit            | Interactive dashboard   |
| Matplotlib & Seaborn | Data visualisation      |

---

## 🧠 Machine Learning Approach

ReviewGuard AI uses a text classification pipeline consisting of:

1. **Text preprocessing:** Preparing review text for analysis.
2. **Feature extraction:** TF-IDF converts textual reviews into numerical features.
3. **Model training:** Logistic Regression learns patterns from labelled review data.
4. **Prediction:** The trained pipeline classifies reviews into two categories:
   - Potentially Deceptive
   - Likely Honest

### Model Evaluation

The initial Logistic Regression evaluation produced the following results:

| Metric    |  Score |
| --------- | -----: |
| Accuracy  | 76.85% |
| Precision | 78.02% |
| Recall    | 91.55% |
| F1-score  | 84.25% |

**Important:** These results measure agreement with the dataset's reviewer-level labels. They do not establish that individual reviews are genuinely fraudulent or honest. Further validation using independently verified labels is needed.

---

## 🏗️ Project Architecture

```text
ReviewGuard-AI/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── reviewguard_pipeline.joblib
│   └── model_info.json
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_text_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── reports/
│
├── src/
│   ├── url_handler.py
│   ├── platform_detector.py
│   ├── html_review_parser.py
│   ├── review_connectors.py
│   ├── amazon_connector.py
│   ├── flipkart_connector.py
│   ├── hybrid_review_collector.py
│   └── review_processors.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Implemented Features

### 1. Review Data Input

### 2. HTML Review Parsing

### 3. Product URL Handling

### 4. Machine Learning Analysis

### 5. Interactive Dashboard

---

## 📥 How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ReviewGuard-AI
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the dashboard

```bash
streamlit run app/app.py
```

---

## 📂 How to Use ReviewGuard AI

1. Open the Streamlit dashboard.
2. Optionally enter a supported product URL for platform identification.
3. Obtain review data from a source you are authorised to use.
4. Upload a CSV file or supported HTML file containing review information.
5. Run the analysis.
6. Explore the resulting classifications, distributions, and review insights.
7. Download the analysed results if required.

---

## ⚠️ Current Limitations

- Product URL validation and platform identification are implemented, but entering a product URL does not automatically retrieve its reviews.
- Automatic live review collection from Amazon and Flipkart is not currently configured.
- CSV and HTML uploads are the available review data ingestion methods.
- HTML extraction depends on the review information being present in the uploaded file and matching supported HTML structures.
- Dynamically loaded reviews may not be included in a saved HTML file.
- Model predictions are indicators, not verified fraud determinations.
- The training dataset contains reviewer-level classifications, which are not independently verified ground-truth labels for every review.

---

## 🔭 Future Improvements

1. **Authorised Data Integration:** Explore official APIs, platform permissions, and authorised third-party providers for review collection.
2. **Browser Extension:** Investigate a browser extension for supported and permitted review data sources.
3. **Improved HTML Parsing:** Expand compatibility with additional permitted review structures.
4. **Advanced Review Intelligence:** Introduce stronger product-level evidence aggregation and reviewer-pattern analysis.
5. **Explainable AI:** Improve explanations of the factors influencing review classifications.
6. **Model Validation:** Evaluate performance using independently verified review labels and more representative datasets.
7. **Deployment:** Improve deployment, testing, and accessibility of the application.

---

## 📌 Project Status

**Version:** 1.0

**Status:** Core ML pipeline and interactive review analysis dashboard implemented.

ReviewGuard AI currently supports analysis of user-supplied review datasets. Automatic live review collection is a future improvement dependent on authorised data access.

---

## 👩‍💻 Project Focus

This project explores the practical application of machine learning and NLP to product review analysis, with an emphasis on responsible data collection, transparent predictions, and evidence-based product insights.
