# Source-to-Target Mapping

| SAP Table | SAP Column | Target Table | Target Column | Transformation |
|---|---|---|---|---|
| VBAK | VBELN | fact_sales_orders | vbeln | cast to VARCHAR(10) |
| VBAK | ERDAT | fact_sales_orders | date_key | YYYYMMDD integer key |
| VBAK | KUNNR | fact_sales_orders | customer_key | lookup current dim_customer |
| VBAK | WERKS | fact_sales_orders | plant_key | lookup dim_plant |
| VBAP | POSNR | fact_sales_orders | posnr | cast to INT |
| VBAP | MATNR | fact_sales_orders | material_key | lookup dim_material |
| VBAP | KWMENG | fact_sales_orders | quantity | cast to DECIMAL(15,3) |
| VBAP | NETPR | fact_sales_orders | unit_price | cast to DECIMAL(15,2) |
| MARA | MAKTX | dim_material | material_name | trim |
| KNA1 | NAME1 | dim_customer | customer_name | trim; SCD2 tracked |
| T001W | NAME1 | dim_plant | plant_name | trim |
