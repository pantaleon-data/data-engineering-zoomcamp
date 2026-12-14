{{config(materialized='table')}}

with trips as (

    select * from {{ref('int_trips_unioned')}}

),
deduplicated as (
    select *
    from(
        select *,
        row_number() over (partition by trip_id order by pickup_datetime) as row_num
        from trips
    )
    where row_num = 1
),

pickup_zones as (
    select * from {{ref('dim_zones')}}
    where borough != 'Unknown'
),

dropoff_zones as (
    select * from {{ref('dim_zones')}}
    where borough != 'Unknown'
)

select
    t.trip_id,
    t.vendor_id,
    t.service_type,
    t.rate_code_id,

    t.pickup_location_id,
    pz.borough as pickup_borough,
    pz.zone    as pickup_zone,
    t.dropoff_location_id,
    dz.borough as dropoff_borough,
    dz.zone    as dropoff_zone,

    t.pickup_datetime,
    t.dropoff_datetime,
    t.store_and_fwd_flag,
    t.passenger_count,
    t.trip_distance,
    t.trip_type,

    t.fare_amount,
    t.extra,
    t.mta_tax,
    t.tip_amount,
    t.tolls_amount,
    t.ehail_fee,
    t.improvement_surcharge,
    t.total_amount,
    t.payment_type,
    case t.payment_type
        when 1 then 'Credit Card'
        when 2 then 'Cash'
        when 3 then 'No Charge'
        when 4 then 'Dispute'
        when 5 then 'Unknown'
        when 6 then 'Voided trip'
        else 'Unrecorded'
    end as payment_type_description

from deduplicated t
inner join pickup_zones pz on t.pickup_location_id = pz.location_id
inner join dropoff_zones dz on t.dropoff_location_id = dz.location_id