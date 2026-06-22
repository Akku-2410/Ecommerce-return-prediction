import sqlite3
import pandas as pd
import numpy as np
import os

def build_relational_warehouse():
    os.makedirs('warehouse', exist_ok=True)
    conn = sqlite3.connect('warehouse/ecommerce.db')
    cursor = conn.cursor()
    
    # Create User Dimensions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dim_users (
            user_id TEXT PRIMARY KEY,
            signup_channel TEXT,
            customer_tenure_days INTEGER
        )
    ''')
    
    # Create Product Dimensions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dim_products (
            product_id TEXT PRIMARY KEY,
            category TEXT,
            price REAL,
            cost_of_goods REAL
        )
    ''')
    
    # Create Fact Orders Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fact_orders (
            order_id TEXT PRIMARY KEY,
            user_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            multi_size_bracket_order INTEGER,
            historical_return_count INTEGER,
            returned INTEGER
        )
    ''')
    
    # Generate Mock Data
    np.random.seed(42)
    n_records = 5000
    
    user_ids = [f"USR-{i:04d}" for i in range(1, 1001)]
    product_ids = [f"PRD-{i:03d}" for i in range(1, 101)]
    channels = ['Meta Ads', 'Google Search', 'TikTok Ads', 'Organic']
    categories = ['Apparel', 'Electronics', 'Home', 'Footwear', 'Beauty']
    
    # Populate Users
    users_data = pd.DataFrame({
        'user_id': user_ids,
        'signup_channel': np.random.choice(channels, 1000),
        'customer_tenure_days': np.random.randint(10, 730, 1000)
    })
    users_data.to_sql('dim_users', conn, if_exists='replace', index=False)
    
    # Populate Products
    prices = np.round(np.random.uniform(15.0, 150.0, 100), 2)
    products_data = pd.DataFrame({
        'product_id': product_ids,
        'category': np.random.choice(categories, 100),
        'price': prices,
        'cost_of_goods': np.round(prices * np.random.uniform(0.3, 0.5, 100), 2)
    })
    products_data.to_sql('dim_products', conn, if_exists='replace', index=False)
    
    # Populate Fact Orders with return patterns
    chosen_users = np.random.choice(user_ids, n_records)
    chosen_products = np.random.choice(product_ids, n_records)
    multi_size = np.random.choice([0, 1], n_records, p=[0.88, 0.12])
    hist_returns = np.random.choice([0, 1, 2, 3], n_records, p=[0.6, 0.25, 0.1, 0.05])
    
    # Return calculation logic: size discrepancy and high past returns drive return rates
    base_prob = 0.10 + (multi_size * 0.45) + (hist_returns * 0.08)
    base_prob = np.clip(base_prob, 0, 0.95)
    returned_flags = np.random.binomial(1, base_prob)
    
    orders_data = pd.DataFrame({
        'order_id': [f"ORD-{i:05d}" for i in range(1, n_records + 1)],
        'user_id': chosen_users,
        'product_id': chosen_products,
        'quantity': np.random.randint(1, 3, n_records),
        'multi_size_bracket_order': multi_size,
        'historical_return_count': hist_returns,
        'returned': returned_flags
    })
    orders_data.to_sql('fact_orders', conn, if_exists='replace', index=False)
    
    conn.close()
    print("Relational Database generated successfully within /warehouse/ecommerce.db")

if __name__ == '__main__':
    build_relational_warehouse()