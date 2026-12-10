{{config(materialized='view')}}

with source as (
    select * from {{source('raw_data', 'yellow_tripdata')}}
),
renamed as (
    select
        cast(VendorID as integer)                    as vendor_id,
        cast(RatecodeID as integer)                  as rate_code_id,
        cast(PULocationID as integer)                as pickup_location_id,
        cast(DOLocationID as integer)                as dropoff_location_id,

        cast(tpep_pickup_datetime as timestamp)      as pickup_datetime,
        cast(tpep_dropoff_datetime as timestamp)     as dropoff_datetime,

        store_and_fwd_flag,
        cast(passenger_count as integer)             as passenger_count,
        cast(trip_distance as double)                as trip_distance,
        cast(1 as integer)                           as trip_type,

        cast(fare_amount as double)                  as fare_amount,
        cast(extra as double)                        as extra,
        cast(mta_tax as double)                      as mta_tax,
        cast(tip_amount as double)                   as tip_amount,
        cast(tolls_amount as double)                 as tolls_amount,
        cast(0 as double)                            as ehail_fee,
        cast(improvement_surcharge as double)        as improvement_surcharge,
        cast(total_amount as double)                 as total_amount,
        cast(payment_type as integer)                as payment_type
    
    from source
    where VendorID is not null
)

select * from renamed


