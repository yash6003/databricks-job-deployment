# Databricks notebook source

# Step 1: Import required functions
from pyspark.sql.functions import col, current_timestamp

# Step 2: Create sample data
data = [
    (101, "Rahul", "IT", 50000),
    (102, "Amit", "HR", 45000),
    (103, "Neha", "IT", 60000),
    (104, "Priya", "Finance", 55000)
]

columns = ["emp_id", "emp_name", "department", "salary"]

df = spark.createDataFrame(data, columns)

# Step 3: Display the data
display(df)

# Step 4: Add processing timestamp
final_df = df.withColumn(
    "processed_at",
    current_timestamp()
)

# Step 5: Display processed data
display(final_df)

# Step 6: Print completion message
print("Databricks Job executed successfully!")
