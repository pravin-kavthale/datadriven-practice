from pyspark.sql.functions import (
    col, lower, trim, substring_index
)
df1 = api_calls.select(trim(lower(substring_index(col('endpoint'),'/',4))).alias('endpoint')).distinct()
df2 = rate_limits.select(trim(lower(substring_index(col('endpoint'),'/',4))).alias('endpoint')).distinct()
    
df1.union(df2).distinct()
