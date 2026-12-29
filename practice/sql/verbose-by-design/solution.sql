select
    trim(endpoint) as endpoint,
    avg(LENGTH(TRIM(BOTH '/' FROM TRIM(endpoint)))
    - LENGTH(REPLACE(TRIM(BOTH '/' FROM TRIM(endpoint)), '/', ''))
    + 1) AS word_count
from api_calls
group by trim(endpoint)
