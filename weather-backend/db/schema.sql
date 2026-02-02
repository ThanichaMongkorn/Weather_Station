CREATE TABLE station(
    station_id SERIAL PRIMARY KEY,
    station_name TEXT NOT NULL,
    latitude DECIMAL(8,6) NOT NULL,
    longitude DECIMAL(9,6) NOT NULL,
    installed_date DATE NOT NULL
    
);

CREATE TABLE weather_db(
    station_id INT REFERENCES station(station_id),
    recorded TIMESTAMP NOT NULL,
    air_temp FLOAT,
    humidity INT,
    air_pressure FLOAT,
    rainfall FLOAT,
    wind_speed FLOAT,
    wind_direction TEXT,
    light_lux FLOAT,
    solar_temp FLOAT,

    PRIMARY KEY (station_id,recorded)

);

CREATE TABLE weather_forecast(
    station_id INT REFERENCES station(station_id),
    recorded TIMESTAMP NOT NULL,
    forecast_time TIMESTAMP NOT NULL,
    air_temp FLOAT,
    humidity INT,
    air_pressure FLOAT,
    rainfall FLOAT,
    wind_speed FLOAT,
    wind_direction TEXT,
    light_lux FLOAT,

    PRIMARY KEY (station_id, forecast_time)
    
);

CREATE TABLE pv_prediction(
    station_id INT REFERENCES station(station_id),
    forecast_time TIMESTAMP NOT NULL,
    pv_output FLOAT,

    PRIMARY KEY (station_id, forecast_time)
);
