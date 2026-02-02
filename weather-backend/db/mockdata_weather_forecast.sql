INSERT INTO weather_forecast(
  station_id,
  recorded,
  forecast_time,
  air_temp,
  humidity,
  air_pressure,
  rainfall,
  wind_speed,
  wind_direction,
  light_lux
)
VALUES (
  1,
  NOW(),
  NOW() + INTERVAL '1 HOURS',
  33.0,
  60,
  1010,
  1.0,
  4.0,
  'E',
  900
);