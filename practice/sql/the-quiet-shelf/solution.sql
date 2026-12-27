select 
    product_id,
    product_name,
    category
from products p 
where not exists (
    select 1
    from transactions t
    where p.product_id = t.product_id
)
