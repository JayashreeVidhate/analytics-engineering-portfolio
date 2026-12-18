-- Staging model: light cleaning on raw sales
WITH source AS (
    SELECT * FROM {{ source('raw', 'sales') }}
),
renamed AS (
    SELECT
        sale_id,
        CAST(sale_date AS DATE) AS sale_date,
        UPPER(TRIM(product_code)) AS product_code,
        UPPER(TRIM(region_code))  AS region_code,
        quantity,
        unit_price,
        quantity * unit_price AS revenue
    FROM source
    WHERE sale_id IS NOT NULL
)
SELECT * FROM renamed
