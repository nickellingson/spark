from pyspark.sql import SparkSession

import pandas as pd

df = pd.read_excel('Book1.xlsx')
print(df)

df_csv = pd.read_csv('Book2.csv')
print(df_csv)

spark = SparkSession.builder.appName('Practice').getOrCreate()

df_pyspark=spark.read.csv('Book2.csv')
print(df_pyspark)

df_pyspark.show()
get_headers = spark.read.option('header','true').csv('Book2.csv')
print(get_headers)

print(df_pyspark.head(2))
print(df_pyspark.printSchema())
print(get_headers.printSchema())

