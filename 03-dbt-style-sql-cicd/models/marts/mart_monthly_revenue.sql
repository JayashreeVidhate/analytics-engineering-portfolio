-- Final mart: monthly revenue by region and product
SELECT
    DATE_TRUNC('month', sale_date) AS month,
    region_code,
    product_code,
    SUM(quantity) AS total_units,
    SUM(revenue)  AS total_revenue
FROM {{ ref('stg_sales') }}
GROUP BY 1, 2, 3
