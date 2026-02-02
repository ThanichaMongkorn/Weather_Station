import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import SessionLocal
from service.mock_weather_generator import generate_weather
from service.mock_solarcast_service import generate_weather_forecast
from service.mock_pv_prediction_service import predict_pv
from model import weather_forecast


def run_pipeline(station_id: int):
    db = SessionLocal()

    # 1. Mock sensor → weather_db
    generate_weather(db, station_id)

    # 2. Mock solarcast → weather_forecast
    generate_weather_forecast(db, station_id)

    # 3. Use forecast → pv_prediction
    latest_forecast = (
        db.query(weather_forecast)
        .filter(weather_forecast.station_id == station_id)
        .order_by(weather_forecast.forecast_time.desc())
        .first()
    )

    if latest_forecast:
        predict_pv(
            db,
            station_id,
            latest_forecast.forecast_time,
            latest_forecast.light_lux,
        )

    db.close()


if __name__ == "__main__":
    run_pipeline(station_id=1)
