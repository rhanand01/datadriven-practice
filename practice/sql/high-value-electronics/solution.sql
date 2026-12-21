with price_rnk as (
  select 
      product_name,
      price,
      dense_rank() over(order by price desc) as p_rnk
  from products
  where category = 'Electronics'
    and in_stock = True
)
select 
  product_name,
  price
from price_rnk
where p_rnk <= 5
order by price desc
