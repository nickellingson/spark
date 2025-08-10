from pyspark.sql import SparkSession

######## Check
spark = SparkSession.builder.master("local[*]").appName("sanity").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
df = spark.range(0, 10_000_000)
print("count:", df.count())
# simple Parquet round-trip
df2 = df.withColumnRenamed("id", "num")
df2.write.mode("overwrite").parquet("/tmp/pq_test")
print("rows in parquet:", spark.read.parquet("/tmp/pq_test").count())
spark.stop()
