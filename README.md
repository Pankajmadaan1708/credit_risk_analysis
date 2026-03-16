# Credit Risk Prediction Notebook

## Overview

This notebook presents an end-to-end machine learning workflow for predicting borrower default risk. The analysis includes data exploration, preprocessing, model training, evaluation, and model explainability using SHAP.

The goal of this project is to build a predictive model that helps identify high-risk borrowers and supports better credit decision-making for financial institutions.

---

## Dataset

The dataset contains borrower financial and credit information. The target variable indicates whether a borrower experienced serious delinquency within two years.

Key variables include:

* Age
* Monthly Income
* Debt Ratio
* Revolving Utilization of Unsecured Lines
* Number of Times Past Due
* Number of Open Credit Lines

Target variable:

**SeriousDlqin2yrs**

* 1 → Borrower defaulted
* 0 → Borrower did not default

---

## Notebook Structure

The notebook is organized into the following sections:

1. Data Loading
2. Data Exploration and Visualization (EDA)
3. Data Cleaning and Preprocessing
4. Feature Engineering
5. Model Training
6. Model Evaluation
7. Model Explainability (SHAP)
8. Risk Segmentation and Business Insights

---

## Machine Learning Models

The following models were trained and compared:

* Logistic Regression
* Logistic Regression with class weighting
* Random Forest Classifier

Random Forest demonstrated the strongest performance by capturing complex nonlinear relationships between borrower characteristics and default risk.

---

## Model Evaluation Metrics

The models were evaluated using several performance metrics:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC Score

These metrics help assess how effectively the models distinguish between high-risk and low-risk borrowers.

---

## Explainability with SHAP

SHAP (SHapley Additive Explanations) was used to interpret the predictions made by the Random Forest model.

The following SHAP visualizations were included:

* SHAP Summary Plot
* SHAP Feature Importance Plot
* SHAP Dependence Plot
* SHAP Waterfall Plot

These visualizations explain which features most strongly influence credit default predictions.

---

## Key Insights

Important predictors of default include:

* Revolving credit utilization
* Past delinquency history
* Debt ratio
* Monthly income

Borrowers with higher credit utilization and multiple past due payments are significantly more likely to default.

---

## Conclusion

This notebook demonstrates how machine learning and explainable AI can be applied to credit risk analysis. The developed model provides both predictive accuracy and transparency, making it useful for financial risk assessment and decision support.
