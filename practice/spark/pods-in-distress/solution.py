from pyspark.sql.functions import col

df =k8s_pods.filter(col('status').isin('Error','CrashLoopBackOff'))

df  = df.groupby('nspace').agg(count("*").alias('failing_pods')).filter(col('failing_pods')>12)
