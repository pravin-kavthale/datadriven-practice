customers = customers.withColumn('full_name',concat_ws(' ',col('first_name'),col('last_name')))

customers.select('full_name','customer_id','country')\
            .orderBy('full_name','customer_id')
