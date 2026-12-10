{{config(materialized='view')}}

with green as (

    select *, 'Green' as service_type
    from {{ref('stg_green_tripdata')}}
),

yellow as (

    select *, 'Yellow' as service_type
    from {{ref('stg_yellow_tripdata')}}
),

unioned as (

    select * from green
    union all
    select * from yellow
)

select
    md5(concat_ws('|',
        cast(vendor_id as varchar),
        cast(pickup_datetime as varchar),
        cast(dropoff_datetime as varchar),
        cast(pickup_location_id as varchar),
        cast(dropoff_location_id as varchar),
        service_type

    )) as trip_id,
    *
from unioned