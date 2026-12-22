# Customer Churn Prediction & Cost-Sensitive Retention Strategy

An end-to-end machine learning project that goes beyond predicting customer churn to explore how businesses can use churn probabilities to make more informed, cost-conscious customer retention decisions.

**[Live Application](YOUR_RENDER_URL)** | **[GitHub Repository](YOUR_GITHUB_URL)**

---

## 1. Business Problem: Predicting Churn Is Only Half the Problem

For subscription-based businesses such as telecom companies, acquiring a new customer is often more expensive than retaining an existing one. Losing customers therefore has direct implications for revenue and long-term business growth.

However, identifying customers who might leave is not enough. Businesses also need to decide **which customers deserve intervention and how much they should spend trying to retain them.**

Consider two scenarios:

- A company has an expensive, personalised retention programme. Offering it to customers who would have stayed anyway wastes resources.
- A company has a relatively inexpensive retention campaign. It can afford to reach a broader group of potentially dissatisfied customers, even if some of them would not have churned.

This creates a business trade-off between **precision and recall**:

- Higher precision reduces unnecessary spending on customers who are not going to churn.
- Higher recall helps identify a larger proportion of customers who are actually going to churn.

The objective of this project was therefore not simply to maximise classification accuracy, but to develop a model whose predictions could support different retention strategies depending on the company's campaign economics.

## 2. Approach: From Business Understanding to Model Development

### Step 1 — Understanding the Customer Data

Used the Telco Customer Churn dataset, containing 7,043 customer records with demographic, subscription, service usage and billing information.

The dataset contains 1,869 customers who churned, representing approximately 26.5% of the total customer base.

Exploratory Data Analysis was performed to understand how customer characteristics relate to churn, including:

- Customer tenure and total charges.
- Contract type and payment method.
- Internet and phone services.
- Customer demographics and subscribed add-on services.

This helped frame churn as a customer behaviour prediction problem rather than simply a classification exercise.

### Step 2 — Data Preparation and Feature Engineering

Prepared the dataset for machine learning by:

- Handling inconsistent values in `TotalCharges` and converting it into a numerical feature.
- Removing the customer identifier.
- Applying binary encoding to Yes/No variables.
- Applying one-hot encoding to categorical variables such as contract type, internet service and payment method.
- Preparing a consistent set of 26 model features.

### Step 3 — Model Development and Evaluation

Experimented with three classification algorithms:

- Logistic Regression
- Random Forest
- XGBoost

Used hyperparameter optimisation to improve the Random Forest and XGBoost models.

Since the dataset is imbalanced, accuracy alone was not considered sufficient. Model selection focused particularly on:

- **Precision:** How many customers predicted to churn actually churned?
- **Recall:** How many actual churners did the model successfully identify?
- **F1-score:** Balance between precision and recall.
- **PR-AUC:** How effectively the model ranks churners ahead of non-churners across different thresholds.

Hyperparameter optimisation used stratified five-fold cross-validation, with Average Precision as the scoring metric.

### Model Comparison

The following results were obtained on the validation set:

| Model | Accuracy | Precision | Recall | F1-score | PR-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 76.72% | 52.50% | 79.72% | 0.633 | 0.635 |
| Random Forest | 80.27% | 63.23% | 51.83% | 0.570 | 0.634 |
| Tuned Random Forest | 78.00% | 54.44% | 77.75% | 0.640 | **0.665** |
| XGBoost | 80.70% | 64.07% | 53.24% | 0.582 | 0.652 |
| Tuned XGBoost | 77.79% | 54.39% | 73.24% | 0.624 | 0.659 |

The tuned Random Forest achieved the highest validation PR-AUC, while tuned XGBoost offered a competitive alternative.

XGBoost was selected for the final application because its probability predictions could be used to explore the different retention decision strategies developed in this project.

## 3. The Business Decision Layer: Cost-Sensitive Retention Strategies

This is the central part of the project.

Rather than relying on the default classification threshold for every business scenario, I explored how changing the probability threshold affects the trade-off between precision and recall.

The same trained XGBoost model is used for two different retention scenarios.

### Strategy A — Budget-Constrained, Expensive Retention Campaigns

When retention interventions are expensive, the business should be selective about which customers receive them.

The objective is to prioritise precision and reduce false positives, thereby avoiding unnecessary campaign expenditure.

A higher probability threshold of **0.78265244** was selected for this strategy.

### Strategy B — Low-Cost, Broad Retention Campaigns

When retention interventions are inexpensive, the business can afford to reach a wider group of potentially at-risk customers.

The objective shifts towards higher recall, reducing the number of actual churners who are missed.

The default XGBoost classification threshold of **0.5** was used for this strategy.

### Final Test Set Results

| Metric | Expensive Campaign | Cheaper Campaign |
|---|---:|---:|
| Accuracy | 79.06% | 76.22% |
| Precision | **72.04%** | 54.13% |
| Recall | 35.54% | **72.94%** |
| F1-score | 0.476 | **0.621** |
| PR-AUC | 0.636 | 0.636 |

**Business interpretation:**

- The expensive campaign strategy identifies a more selective group of high-risk customers, with approximately 72% precision.
- The cheaper campaign strategy identifies a much larger proportion of actual churners, achieving approximately 73% recall.
- Both strategies use the same underlying model. The difference comes from how its probability predictions are converted into business decisions.

This demonstrates how model outputs can be adapted to different operational priorities without training separate models.

## 4. Application: Turning Predictions into Business Recommendations

Developed an interactive web application that allows users to enter customer information and receive churn predictions.

The application:

1. Collects customer information through an HTML form.
2. Sends the information to a Flask backend using JavaScript.
3. Preprocesses the inputs into the 26 features expected by the trained model.
4. Generates a churn probability using the deployed XGBoost model.
5. Applies the predefined probability thresholds.
6. Returns a retention recommendation.

### Recommendation Logic

| Churn Probability | Recommendation |
|---|---|
| ≥ 0.78265244 | Costly Retention Programme |
| ≥ 0.5 | Cheap Retention Programme |
| < 0.5 | No Retention Programme |

The application demonstrates how a predictive model can be integrated into a simple decision-support workflow.

## 5. Technology Stack

| Component | Technologies |
|---|---|
| Data manipulation | Python, Pandas, NumPy |
| Data visualisation | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| Model optimisation | GridSearchCV, RandomizedSearchCV |
| Frontend | HTML, CSS, JavaScript |
| Backend | Flask |
| Deployment | Render |
| Version control | Git, GitHub |

## 6. Project Architecture

```text
Customer Information
        |
        v
HTML / CSS / JavaScript
        |
        v
     Flask API
        |
        v
  Data Preprocessing
        |
        v
 Trained XGBoost Model
        |
        v
 Churn Probability
        |
        v
 Probability Thresholds
        |
        v
Retention Recommendation
        |
        v
   Frontend Result
```

## 7. Repository Structure

```text
customer-churn-prediction/
│
├── client/
│   ├── app.html
│   ├── app.css
│   └── app.js
│
└── server/
    ├── server.py
    ├── util.py
    ├── requirements.txt
    └── artifacts/
        ├── churn_model.pkl
        ├── columns.json
        └── thresholds.json
```

## 8. Running the Project Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_URL
cd customer-churn-prediction
```

Install the dependencies:

```bash
cd server
pip install -r requirements.txt
```

Start the application:

```bash
python server.py
```

Open the application at:

```text
http://127.0.0.1:5000/
```

## 9. Limitations and Future Scope

The current application predicts the likelihood of churn, but a high-risk customer is not necessarily a customer who can be persuaded to stay.

The retention recommendations are based on probability thresholds and an assumed difference in campaign costs. Actual campaign effectiveness and optimal budget allocation have not yet been established using intervention data.

Potential extensions include:

- **Uplift Modelling:** Identify customers whose churn behaviour is most likely to change as a result of a retention intervention.
- **Customer Lifetime Value (CLV):** Incorporate expected customer value when prioritising retention expenditure.
- **Campaign ROI Optimisation:** Integrate campaign costs, customer value and intervention effectiveness to estimate expected business returns.
- **Model Explainability:** Use SHAP to understand the factors contributing to individual churn predictions.
- **Monitoring:** Track model performance and prediction quality as new customer data becomes available.

## 10. Key Takeaway

This project explores the transition from predictive modelling to business-oriented decision support.

Instead of treating churn prediction as an isolated classification problem, it examines how probability estimates, evaluation metrics and decision thresholds can be used to support different customer retention strategies.

**The goal is not just to predict which customers might leave, but to make those predictions useful for business decisions.**
