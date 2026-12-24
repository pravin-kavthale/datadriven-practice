with cte as(
    select
      sum(total_amount) as total_revenue,
      month(transaction_date) as revenue_month,
      year(transaction_date) as revenue_year,
      user_id
    from transactions
    group by user_id,month(transaction_date),year(transaction_date)
  )
  
  select
    c1.user_id,
    c1.revenue_year,
    c1.revenue_month,
    c1.total_revenue as  revenue,
    c1.total_revenue-COALESCE(c2.total_revenue,0) as revenue_change
  from cte  c1
  left  join  cte c2 
  on c1.user_id =  c2.user_id
  and (
          (c1.revenue_year = c2.revenue_year AND c1.revenue_month = c2.revenue_month + 1)
        OR
        (c1.revenue_year = c2.revenue_year + 1 AND c1.revenue_month = 1 AND c2.revenue_month = 12)
  )
