-- Fact table
CREATE TABLE IF NOT EXISTS fact_sales_orders (
    order_line_key SERIAL PRIMARY KEY,
    date_key INT REFERENCES dim_date(date_key),
    customer_key INT REFERENCES dim_customer(customer_key),
    material_key INT REFERENCES dim_material(material_key),
    plant_key INT REFERENCES dim_plant(plant_key),
    vbeln VARCHAR(10),
    posnr INT,
    quantity DECIMAL(15,3),
    unit_price DECIMAL(15,2),
    revenue DECIMAL(15,2)
);

-- Populate from staging
INSERT INTO fact_sales_orders
    (date_key, customer_key, material_key, plant_key, vbeln, posnr, quantity, unit_price, revenue)
SELECT
    CAST(TO_CHAR(h.erdat, 'YYYYMMDD') AS INT),
    c.customer_key,
    m.material_key,
    p.plant_key,
    h.vbeln,
    i.posnr,
    i.kwmeng,
    i.netpr,
    i.kwmeng * i.netpr
FROM stg_vbap i
JOIN stg_vbak h   ON i.vbeln = h.vbeln
JOIN dim_customer c ON h.kunnr = c.kunnr AND c.is_current = TRUE
JOIN dim_material m ON i.matnr = m.matnr
JOIN dim_plant   p  ON h.werks = p.werks;
