from sqlalchemy.orm import Session
from model import pv_prediction


def predict_pv(db: Session, station_id: int, forecast_time, light_lux):
    pv_output = round(light_lux / 3000, 2)

    record = pv_prediction(
        station_id=station_id,
        forecast_time=forecast_time,
        pv_output=pv_output,
    )

    db.add(record)
    db.commit()

    print("✅ PV prediction inserted into pv_prediction")
