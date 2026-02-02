INSERT INTO pv_prediction(
  station_id,
  forecast_time,
  pv_output
)
VALUES (
  1,
  NOW() + INTERVAL '1 HOURS',
  1500.0
);