-- Dimension tables with surrogate keys

CREATE TABLE IF NOT EXISTS dim_customer (
    customer_key SERIAL PRIMARY KEY,
    kunnr VARCHAR(10),
    customer_name VARCHAR(100),
    country VARCHAR(3),
    region VARCHAR(3),
    city VARCHAR(50),
    -- SCD Type 2
    valid_from DATE,
    valid_to DATE,
    is_current BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS dim_material (
    material_key SERIAL PRIMARY KEY,
    matnr VARCHAR(10) UNIQUE,
    material_name VARCHAR(100),
    material_type VARCHAR(4),
    material_group VARCHAR(10),
    gross_weight DECIMAL(10,3)
);

CREATE TABLE IF NOT EXISTS dim_plant (
    plant_key SERIAL PRIMARY KEY,
    werks VARCHAR(4) UNIQUE,
    plant_name VARCHAR(100),
    country VARCHAR(3),
    city VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE,
    year INT, quarter INT, month INT, day INT,
    month_name VARCHAR(20)
);
