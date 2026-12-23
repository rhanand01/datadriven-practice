from pyspark.sql.functions import min,col
df = spark.table('cloud_costs')
result = (
  df.groupBy("region")
    .agg(min(col('amount')).alias("min_cost"))
    .orderBy("region")
  )
result.show()
