# Databricks notebook — Gold layer: business aggregates
from pyspark.sql.functions import sum as _sum, year, month

silver = spark.read.format("delta").load("/FileStore/tables/silver/sales")

gold_monthly = (silver
    .withColumn("year", year("sale_date"))
    .withColumn("month", month("sale_date"))
    .groupBy("year", "month", "region_code", "product_code")
    .agg(_sum("revenue").alias("total_revenue"),
         _sum("quantity").alias("total_units")))

(gold_monthly.write
    .format("delta")
    .mode("overwrite")
    .save("/FileStore/tables/gold/monthly_sales"))

print(f"Gold layer loaded: {gold_monthly.count()} rows")
