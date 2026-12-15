select s.sale_id, s.location_key, s.product_key, s.quantity, s.revenue
from {{ ref('stg_sales') }} as s
