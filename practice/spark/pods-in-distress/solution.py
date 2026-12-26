# -- select 
# --     nspace,
# --     count(*) as failing_pods
# -- from k8s_pods
# -- where status in ('Error','CrashLoopBackOff')
# -- group by nspace
# -- having count(status)  > 12;

from pyspark.sql import functions as F
k_df = spark.read.table("k8s_pods")
result = (
  k_df.filter(F.col("status").isin("Error","CrashLoopBackOff"))
    .groupBy("nspace")
      .agg(F.count("*").alias("failing_pods"))
        .filter(F.col("failing_pods") > 12)
)
display(result)
