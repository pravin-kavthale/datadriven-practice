with cte as (
    select 
    employee_id,
    emp_name,
    department,
    salary,
    dense_rank() over(order by salary desc) as rk
from employees

)
select
    employee_id,
    emp_name,
    department,
    salary
from cte
where  rk=2
