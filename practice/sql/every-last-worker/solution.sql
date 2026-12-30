with cte as(
    select
        started as event_time,
        1 as flag
    from batch_jobs
    union  all
    select
        ended,
        -1
    from batch_jobs
    WHERE ended IS NOT NULL
),
rolling_sum as(
    select
        event_time,
        sum(flag) over(
            order by event_time,flag
            range between unbounded preceding and  current Row
        ) as active_jobs
    from cte
)

select
    max(active_jobs) peak
from rolling_sum
