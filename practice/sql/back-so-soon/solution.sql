select DISTINCT
    t2.user_id,
    t2.transaction_date
from transactions t1
join transactions t2
on t1.user_id = t2.user_id
and datediff(t1.transaction_date,t2.transaction_date) between 1 and 7;
