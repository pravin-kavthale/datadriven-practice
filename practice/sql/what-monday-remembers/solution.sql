with daily_revenue as(
    select
        product_category,
        sale_date,
        sum(revenue) as daily_revenue
    from store_sales_raw
    where dayofweek(sale_date) not in (1,7)
    group by product_category,sale_date
)
select
    product_category,
    sale_Date,
    avg(daily_revenue) over(
                        partition by  product_category
                        order by sale_date
                        range between interval '6 Days' preceding and current row
                        ) as rolling_avg_revenue
from daily_revenue
order by product_category, sale_date
