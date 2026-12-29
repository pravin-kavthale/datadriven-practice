from pyspark.sql.functions import col, year

u = users.alias("u")
t = transactions.alias("t")
p = page_views.alias('p')

df = (
    u.join(
        t,
        col("u.user_id") == col("t.user_id"),
        "inner"
    )
    .select(
        col("u.user_id").alias("user_id"),
        col("u.username").alias("username"),
        col("t.transaction_date").alias("transaction_date"),
        col("t.total_amount").alias("amount")
    )
    .filter(
        year(col('transaction_date')) == 2026
    )
)

df = df.join(p,df.user_id == p.user_id,'left')
        .select(
            col("username").alias("username"),
            col("amount").alias("amount"),
            col("p.user_id").alias("pravin_user_id")
        )
        .filter(col('pravin_user_id').isNull())
        .select(
            col('username'),
            col('amount')
        )
        .orderBy(col("amount").asc())
