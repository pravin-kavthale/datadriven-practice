from pyspark.sql.functions import datediff, col

t1 = transactions.alias("t1")
t2 = transactions.alias("t2")

df = (
    t1.join(t2, t1.user_id == t2.user_id, "inner")
    .select(
        t2.user_id.alias("user_id"),
        t2.transaction_date.alias("t2_transaction_date"),
        t1.transaction_date.alias("t1_transaction_date")
    )
    .filter(
        datediff(
            col("t1_transaction_date"),
            col("t2_transaction_date")
        ).between(1, 7)
    )
    .select("user_id", "t2_transaction_date")
    .dropDuplicates()
    .withColumnRenamed("t2_transaction_date", "transaction_date")
)
