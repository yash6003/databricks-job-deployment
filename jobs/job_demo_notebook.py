# Databricks notebook source

from pyspark.sql.functions import current_timestamp

# COMMAND ----------

# Read job parameter
dbutils.widgets.text("department", "IT")

department = dbutils.widgets.get("department")

print(f"Selected Department: {department}")

# COMMAND ----------

data = [
    (101, "Rahul", "IT", 50000),
    (102, "Amit", "HR", 45000),
    (103, "Neha", "IT", 60000),
    (104, "Priya", "Finance", 55000)
]

columns = ["emp_id", "emp_name", "department", "salary"]

df = spark.createDataFrame(data, columns)

# COMMAND ----------

filtered_df = df.filter(df.department == department)

final_df = filtered_df.withColumn(
    "processed_at",
    current_timestamp()
)

display(final_df)

print("Employee processing completed successfully!")
