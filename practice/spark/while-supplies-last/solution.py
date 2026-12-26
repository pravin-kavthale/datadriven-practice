product = products.filter('in_stock')


p =product.alias('p')
t = transactions.alias('a')

df = p.join(t, p.product_id == t.product_id,'inner')\
        .select(
            p.category,
            t.product_id,
            t.total_amount,
        )
        
df= df.groupby('category')\
    .agg(
        countDistinct('product_id').alias('products_sold'),
        sum('total_amount').alias('total_revenue')
    )

df = df.orderBy(col("total_revenue").desc())
