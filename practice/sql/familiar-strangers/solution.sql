select
    distinct( trim ( lower(substring_index(endpoint,'/',4)))) as endpoint
from api_calls
union
select
    distinct(trim( lower(substring_index(endpoint,'/',4)))) as endpoint
from rate_limits
