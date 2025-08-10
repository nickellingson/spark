from pyspark.sql import SparkSession

spark = SparkSession.builder.appName('Dataframe').getOrCreate()

print(spark)
spark_df = spark.read.option('header','true').csv('Book2.csv', inferSchema=True)
spark_df.show()
print(spark_df.printSchema())

print(spark_df.columns)
print(spark_df.head(3))

# Select
print(spark_df.select('Name').show())
print(spark_df.select(['Name', 'Experience']))

print(spark_df.dtypes)
spark_df.describe().show()

spark_df = spark_df.withColumn('Experience After 2 years',spark_df['Experience']+2)
spark_df.show()

spark_df = spark_df.drop('Experience After 2 years')
spark_df.show()

spark_df = spark_df.withColumnRenamed('Name', 'New Name')
spark_df.show()