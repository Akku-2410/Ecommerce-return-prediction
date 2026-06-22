SELECT 
    f.order_id,
    f.user_id,
    f.product_id,
    f.quantity,
    f.multi_size_bracket_order,
    f.historical_return_count,
    u.customer_tenure_days,
    u.signup_channel,
    p.category,
    p.price,
    p.cost_of_goods,
    (f.quantity * p.price) AS gross_revenue,
    f.returned
FROM fact_orders f
INNER JOIN dim_users u ON f.user_id = u.user_id
INNER JOIN dim_products p ON f.product_id = p.product_id;