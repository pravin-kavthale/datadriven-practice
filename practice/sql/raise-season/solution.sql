with top_employees as(
    select
        department,
        employee_id,
        emp_name,
        salary,
        row_number() over(partition by department order by salary desc) as rk
    from employees
)
select
    department,
    employee_id,
    emp_name,
    salary
from top_employees
where rk<=10
order by department,salary desc
