# Databricks notebook source

from pyspark.sql.functions import current_timestamp

# COMMAND ----------

# Read job parameter
dbutils.widgets.text("status", "Active")

status = dbutils.widgets.get("status")

print(f"Selected Status: {status}")

# COMMAND ----------

data = [
    (101, "Rahul", "Active"),
    (102, "Amit", "Inactive"),
    (103, "Neha", "Active")
]

columns = ["customer_id", "customer_name", "status"]

df = spark.createDataFrame(data, columns)

# COMMAND ----------

filtered_df = df.filter(df.status == status)

final_df = filtered_df.withColumn(
    "processed_at",
    current_timestamp()
)

display(final_df)

print("Customer processing completed successfully!")
