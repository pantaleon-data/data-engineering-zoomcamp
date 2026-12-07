-- select columns relevant to build the model
SELECT
    passenger_count,
    trip_distance,
    PULocationID,
    DOLocationID,
    payment_type,
    fare_amount,
    tolls_amount,
    tip_amount
FROM `taxi-rides-ny.nytaxi.yellow_tripdata_partitioned`
WHERE fare_amount != 0;