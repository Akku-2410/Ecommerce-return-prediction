🛒 E-Commerce Return Propensity & Margin Optimization

📌 Executive Summary

High product return rates silently destroy e-commerce net margins and complicate warehouse logistics. This project moves beyond standard historical reporting by implementing a predictive data pipeline. It extracts historical transactional data via SQL, trains a Machine Learning Classifier (Scikit-Learn) to predict the probability of future returns, and visualizes the financial impact using a Power BI semantic layer and custom DAX.

🏗️ Enterprise Architecture

Data Warehouse (SQLite): Houses normalized multi-table schemas (fact_orders, dim_users, dim_products).

Predictive Engine (Python / Pandas / Scikit-Learn): Extracts SQL data, engineers behavioral features (e.g., multi-size ordering habits, customer tenure), and applies a Random Forest Classifier to score return probabilities for every pending order.

Semantic Layer (Power BI): Connects to the pipeline output via ODBC, utilizing an OBT (One Big Table) data model and advanced DAX to calculate Risk-Adjusted Net Revenue rather than standard Gross Merchandise Value.

📊 Power BI Dashboard & Data Model

Executive Margin Dashboard

(Ensure you upload your dashboard screenshot to the repository and name it dashboard.png)


Flattened Analytical Table (OBT) Model

(Ensure you upload your model view screenshot to the repository and name it data_model.png)


💻 Core DAX Logic Implemented

Instead of relying on basic sums, the reporting platform calculates true net yield by penalizing gross revenue based on the Machine Learning-generated risk score:

Predicted_Return_Risk_Liability = 
SUMX(
    predicted_orders_output, 
    predicted_orders_output[gross_revenue] * predicted_orders_output[return_probability_score]
)


Risk_Adjusted_Net_Revenue = 
[Gross_GMV] - [Predicted_Return_Risk_Liability]


🚀 Business Value Delivered

Financial Protection: Allows the C-Suite to report on expected net margins rather than artificially inflated gross sales that will be wiped out by future refunds.

Marketing Optimization: Recalibrates Customer Acquisition Cost (CAC) and channel ROI by penalizing ad channels that acquire high-returning users.

Proactive Interventions: Identifies high-risk orders before they ship, allowing customer success teams to intervene and verify sizing proactively.