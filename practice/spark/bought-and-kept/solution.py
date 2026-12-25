real_purchase= transactions.filter(transactions.total_amount >0)

real_purchase = real_purchase.groupby('user_id')\
            .agg(
                count('transaction_id').alias('purchase_count'),
                sum('total_amount').alias('total_spent')
                )\
            .filter("purchase_count > 12")
        
r= real_purchase.alias('r')
u =users.alias('u')

df = u.join(r,u.user_id==r.user_id,how='inner')\
        .select(
            u.username,
            r.purchase_count,
            r.total_spent
        )\
        .orderBy(r.total_spent.desc())
