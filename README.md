# Machine Learning Projects Collection

A collection of exploratory machine-learning projects implemented primarily in Python and Jupyter notebooks. The repository covers supervised learning, regression, classification, recommendation systems, natural-language processing, computer vision, clustering and time-series forecasting.

These projects are retained as a learning archive. They use historical datasets and older experimentation workflows; results should not be treated as production benchmarks or deployment-ready models.

## Project catalogue

| Project | Area | Main task |
|---|---|---|
| [BigMart Sales Prediction](<Bigmart Sales Prediction Analysis - Regression/>) | Regression | Predict product sales across stores |
| [Bike Sharing Demand](<Bike Sharing Demand Analysis - Regression/>) | Regression | Forecast bike rental demand |
| [Black Friday Sales Prediction](<Black Friday Sales Prediction Analysis - Regression/>) | Regression | Predict retail purchase amounts |
| [Boston Housing Prediction](<Boston Housing Prediction Analysis - Regression/>) | Regression | Explore housing-price prediction |
| [Face Detection with OpenCV](<Face Detection (OpenCV) - Computer Vision/>) | Computer vision | Detect faces using Haar cascades |
| [IMDb Movie Recommendation](<IMDB Movies Dataset - Recommendation Engine/>) | Recommendation | Content-based movie recommendations |
| [Image-to-Text OCR](<Image to Text Conversion & Extraction - OCR/>) | Computer vision / OCR | Extract text and fields from images |
| [Iris Classification](<Iris dataset analysis - Classification/>) | Classification | Classify iris flower species |
| [Loan Prediction](<Loan Prediction Analysis - Classification/>) | Classification | Explore loan-approval prediction |
| [Million Songs Recommendation](<Million Songs Dataset - Recommendation Engine/>) | Recommendation | Popularity, content-based and collaborative filtering |
| [SMS Spam Detection](<SMS Spam Detection Analysis - NLP/>) | NLP | Classify SMS messages as spam or ham |
| [Word-Frequency Text Summarisation](<Text Summarization using Word Frequency - NLP/>) | NLP | Extract salient sentences from text |
| [Traffic Forecasting](<Traffic Forecast - Time Series Analysis/>) | Time series | Forecast traffic counts |
| [Türkiye Student Evaluation Clustering](<Turkiye Student Evaluation Analysis - Clustering/>) | Clustering | Explore student course-evaluation patterns |
| [Twitter Hate-Speech Classification](<Twitter Sentiment Analysis - NLP/>) | NLP | Classify racist/sexist content in tweets |
| [Water Quality Classification](<Water Quality Classification/>) | Classification | Predict the dataset's potability label |
| [Wine Quality Prediction](<Wine Quality Prediction Analysis - Classification/>) | Classification | Classify wine quality from physicochemical features |
| [Audio Learning](audio-learning/) | Audio / signal processing | Explore audio-processing concepts in notebooks |
| [ML Algorithms by Hand](ml-algorithms-by-hand/) | ML fundamentals | Implement linear, regularized and tree-based models with visual explanations |

## Repository structure

Each project folder generally contains:
- A Jupyter notebook with exploratory analysis and model experiments.
- A project-specific README describing the dataset, libraries and approach.
- A local dataset or supporting files where included.

Some projects include larger datasets or supporting assets. The Million Songs project, for example, includes compressed dataset archives. Check each project folder for its own instructions and data provenance.

## Technology

- Python and Jupyter Notebook
- pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn
- NLTK
- OpenCV and Tesseract OCR
- XGBoost, LightGBM and Prophet in selected projects

The exact dependencies vary by notebook. There is no single maintained environment or common application entry point for the full collection.

## How to explore

1. Open the project folder that matches the topic you want to study.
2. Read its project-specific README for dataset context and original references.
3. Open the notebook in Jupyter or Google Colab.
4. Install the libraries required by that notebook and update older APIs as needed.
5. Check dataset paths and download instructions; some notebooks may assume a local file layout.

## Important limitations and responsible use

- The notebooks are educational experiments, not production systems. Metrics reported in individual project READMEs are historical results and have not been independently re-evaluated here.
- Dataset versions, source links, library APIs and model practices may have changed. Reproduce results before relying on them.
- Some datasets contain demographic, social-media, financial or other sensitive attributes. Use them only under the dataset's terms and with appropriate privacy and fairness safeguards.
- The loan-approval and water-potability examples must not be used to make real lending or public-health decisions. They are exercises on historical datasets, not validated decision systems.
- Face detection is not identity recognition. Use camera images only with appropriate consent and lawful purpose.
- The Boston Housing dataset contains historically problematic demographic variables and should be approached critically; do not interpret its outputs as neutral or suitable for real-world housing decisions.
- Check the licence and permitted use of each dataset and supporting asset before redistribution.

## Project context

This repository is a broad collection of machine-learning practice projects. It is useful as a record of foundational experimentation across several ML domains, but individual notebooks should be modernised, tested and documented before being presented as standalone portfolio projects.
