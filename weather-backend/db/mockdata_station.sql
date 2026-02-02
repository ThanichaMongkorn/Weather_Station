INSERT INTO station(
    station_name,
    latitude,
    longitude,
    installed_date
)
VALUES (
    '30th Anniversary Building, Faculty of Engineering',
    18.795715,
    98.952961,
    '2025-12-23'
);


INSERT INTO weather_db (
  station_id,
  recorded,
  rainfall,
  wind_speed,
  wind_direction,
  light_lux,
  air_temp,
  humidity,
  air_pressure,
  solar_temp
)
VALUES (
  1,
  NOW(),
  2.5,
  3.2,
  'NE',
  850,
  32.5,
  65,
  1012,
  45.0
);
