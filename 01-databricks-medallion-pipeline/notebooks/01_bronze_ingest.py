# Databricks notebook — Bronze layer ingestion
from pyspark.sql.functions import current_timestamp, lit

BRONZE_PATH = "/FileStore/tables/bronze/"

# Read raw CSV
df_raw = (spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("/FileStore/tables/sales_raw.csv"))

# Add audit columns
df_bronze = (df_raw
    .withColumn("ingested_at", current_timestamp())
    .withColumn("source_system", lit("csv_upload")))

# Write to Delta
(df_bronze.write
    .format("delta")
    .mode("overwrite")
    .save(BRONZE_PATH + "sales"))

print(f"Bronze layer loaded: {df_bronze.count()} rows")
