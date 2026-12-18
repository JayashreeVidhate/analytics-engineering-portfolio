# Databricks notebook — Silver layer: cleansing and conforming
from pyspark.sql.functions import col, upper, to_date

bronze = spark.read.format("delta").load("/FileStore/tables/bronze/sales")

silver = (bronze
    .dropDuplicates(["sale_id"])
    .filter(col("quantity") > 0)
    .withColumn("region_code", upper(col("region_code")))
    .withColumn("sale_date", to_date("sale_date"))
    .withColumn("revenue", col("quantity") * col("unit_price")))

(silver.write
    .format("delta")
    .mode("overwrite")
    .save("/FileStore/tables/silver/sales"))

print(f"Silver layer loaded: {silver.count()} rows")
