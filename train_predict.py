import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def run_predictive_pipeline():
    # 1. Read directly from the relational database
    conn = sqlite3.connect('warehouse/ecommerce.db')
    
    query = """
        SELECT 
            f.order_id, f.user_id, f.product_id, f.quantity,
            f.multi_size_bracket_order, f.historical_return_count,
            u.customer_tenure_days, u.signup_channel,
            p.category, p.price, p.cost_of_goods,
            (f.quantity * p.price) AS gross_revenue,
            f.returned
        FROM fact_orders f
        INNER JOIN dim_users u ON f.user_id = u.user_id
        INNER JOIN dim_products p ON f.product_id = p.product_id
    """
    
    df = pd.read_sql_query(query, conn)
    
    # 2. Separate Features and Target Labels
    feature_cols = ['multi_size_bracket_order', 'historical_return_count', 
                    'customer_tenure_days', 'signup_channel', 'category', 'price']
    X = df[feature_cols]
    y = df['returned']
    
    # 3. Handle Categorical Preprocessing
    categorical_features = ['signup_channel', 'category']
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore', drop='first'), categorical_features)
        ],
        remainder='passthrough'
    )
    
    # 4. Build Pipeline with a Random Forest Classifier
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42))
    ])
    
    # Split for scoring evaluation integrity
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    pipeline.fit(X_train, y_train)
    
    # Train on complete set to output portfolio predictions
    pipeline.fit(X, y)
    
    # 5. Generate Predictions and Risk Score Probabilities
    df['predicted_return'] = pipeline.predict(X)
    # Extract probability score for the positive class (returned)
    df['return_probability_score'] = pipeline.predict_proba(X)[:, 1]
    
    # Save the output back to the database as a new table for Power BI connection
    df.to_sql('predicted_orders_output', conn, if_exists='replace', index=False)
    conn.close()
    print("Machine learning predictions written to database table: 'predicted_orders_output'")

if __name__ == '__main__':
    run_predictive_pipeline()