-- Staging tables (mirror SAP source structure)
CREATE TABLE IF NOT EXISTS stg_vbak (
    vbeln VARCHAR(10), erdat DATE, kunnr VARCHAR(10), werks VARCHAR(4),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stg_vbap (
    vbeln VARCHAR(10), posnr INT, matnr VARCHAR(10),
    kwmeng DECIMAL(15,3), netpr DECIMAL(15,2),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stg_mara (
    matnr VARCHAR(10), maktx VARCHAR(100), mtart VARCHAR(4),
    matkl VARCHAR(10), brgew DECIMAL(10,3),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stg_kna1 (
    kunnr VARCHAR(10), name1 VARCHAR(100), land1 VARCHAR(3),
    regio VARCHAR(3), ort01 VARCHAR(50),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stg_t001w (
    werks VARCHAR(4), name1 VARCHAR(100), land1 VARCHAR(3), ort01 VARCHAR(50),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
