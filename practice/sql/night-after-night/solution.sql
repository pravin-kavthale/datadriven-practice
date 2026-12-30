with healthy_date as(
    select
        task_name,
        logical_date
    from pipeline_runs
    where run_state in ('success','skipped')
),
cte2 as(
    select
        task_name,
        logical_date,
        lag(logical_date) over(partition by task_name order by logical_date) as previous_date
    from healthy_date 
)

select
    task_name,
    logical_date
from cte2 
where datediff(logical_date,previous_date) > 1
