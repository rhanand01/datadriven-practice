select 
    ci.content_type as content_type,
    count(cv.view_id) as view_count
from content_views cv
inner join content_items ci
on cv.content_id = ci.content_id 
group by ci.content_type
order by ci.content_type;
