with cte as
(
    select 
        salary,
        department,
        dense_rank() over(partition  by department order by salary desc) as rk
    from employees
)
select
    department,
    avg(salary) as fifth_highest_salary
from cte
where rk = 5
group by department
