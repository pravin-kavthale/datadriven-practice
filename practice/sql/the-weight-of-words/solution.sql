select
    LOWER(author) AS author,
    repo_name,
    round(avg(length(trim(message))),2) as avg_msg_len,
    count(*) as commit_count,
    round(avg(added),2) as avg_lines_added
from repo_commits
where message is not null
group  by LOWER(author),repo_name
having count(*)>2
order by avg_msg_len desc
