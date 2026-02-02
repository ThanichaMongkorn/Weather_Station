from datetime import date, datetime, timedelta, timezone
from sqlalchemy.orm import Session
from sqlalchemy import func
import math

from model import pv_prediction, raw_data, weather_db

# -------------------- Weather metric mapping --------------------
METRIC_COLUMN_MAP = {
    "temperature": "air_temp",
    "humidity": "humidity",
    "pressure": "air_pressure",
    "rainfall": "rain_fall",
    "wind_speed": "wind_speed",
    "wind_direction": "wind_direction_num",
    "sunlight": "light_lux",
}

# -------------------- Solar shape (bell curve weight) --------------------
def solar_weight(hour: int) -> float:
    """
    ให้กราฟเป็นทรงระฆังคว่ำ
    พลังงานเริ่ม ~06:00 สูงสุด ~12:00 และลดลง ~18:00
    """
    if hour < 6 or hour > 18:
        return 0.0
    return math.sin(math.pi * (hour - 6) / 12)

# -------------------- Smooth PV from anchor points --------------------
def smooth_pv_from_anchors(anchor_points: dict, target_date: date, target_total: float = None):
    """
    anchor_points: {"00:00": v, "09:00": v, "22:00": v, "23:55": v}
    target_total: ผลรวมพลังงานที่ต้องการ (ถ้ามีจะทำการ scale ให้เท่ากัน)
    return: hourly smoothed pv [{time, value}]
    """
    base_date = datetime.combine(target_date, datetime.min.time())
    anchors = []

    for t, v in anchor_points.items():
        h, m = map(int, t.split(":"))
        anchors.append((base_date + timedelta(hours=h, minutes=m), v))

    anchors.sort(key=lambda x: x[0])

    result = []
    
    # 1. Generate Shape first
    temp_values = []
    current_total = 0

    for hour in range(24):
        current_time = base_date + timedelta(hours=hour)

        left, right = None, None
        for i in range(len(anchors) - 1):
            if anchors[i][0] <= current_time <= anchors[i + 1][0]:
                left, right = anchors[i], anchors[i + 1]
                break

        if not left or not right:
            pv = 0
        else:
            total = (right[0] - left[0]).total_seconds()
            passed = (current_time - left[0]).total_seconds()
            ratio = passed / total if total else 0

            interpolated = left[1] + ratio * (right[1] - left[1])
            pv = interpolated * solar_weight(hour)
        
        val = max(pv, 0)
        temp_values.append(val)
        current_total += val

    # 2. Scale if target_total is provided
    ratio = 1.0
    if target_total is not None and current_total > 0:
        ratio = target_total / current_total

    for hour, val in enumerate(temp_values):
        scaled_val = val * ratio
        result.append({
            "time": f"{hour:02d}:00",
            "value": round(scaled_val, 2),
        })

    return result

# -------------------- Electric current graph --------------------
def get_electric_current_graph(
    db: Session,
    station_id: int,
    target_date: date,
):
    # DB เก็บเป็น UTC
    start_utc = datetime.combine(target_date, datetime.min.time(), tzinfo=timezone.utc)
    end_utc = start_utc + timedelta(days=1)

    # -------- raw data --------
    raw_rows = (
        db.query(raw_data.timestamp, raw_data.pv_unit)
        .filter(
            raw_data.station_id == station_id,
            raw_data.timestamp >= start_utc,
            raw_data.timestamp < end_utc,
        )
        .order_by(raw_data.timestamp)
        .all()
    )

    # ---- diff raw pv ----
    raw_series = []
    prev_value = None
    anchors = {}
    total_raw_energy = 0

    for r in raw_rows:
        time_str = r.timestamp.strftime("%H:%M")

        if prev_value is None:
            diff_value = 0
        else:
            diff_value = r.pv_unit - prev_value
            if diff_value < 0:
                diff_value = 0
            
            total_raw_energy += diff_value

        raw_series.append({
            "time": time_str,
            "value": round(diff_value, 2),
        })

        # เก็บ anchor 4 จุด
        if time_str in ["00:00", "09:00", "22:00", "23:55"]:
            anchors[time_str] = diff_value

        prev_value = r.pv_unit

    # ---- smooth hourly pv (with scaling) ----
    smoothed_series = smooth_pv_from_anchors(anchors, target_date, target_total=total_raw_energy)

    # -------- prediction --------
    pred_rows = (
        db.query(pv_prediction.forecast_time, pv_prediction.pv_output)
        .filter(
            pv_prediction.station_id == station_id,
            pv_prediction.forecast_time >= start_utc,
            pv_prediction.forecast_time < end_utc,
        )
        .order_by(pv_prediction.forecast_time)
        .all()
    )

    pred_series = [
        {
            "time": r.forecast_time.strftime("%H:%M"),
            "value": r.pv_output,
        }
        for r in pred_rows
    ]

    # -------- prediction aggregated (ตามช่วง raw) --------
    raw_times = [r.timestamp for r in raw_rows]
    pred_aggregated_series = []

    for i, current_time in enumerate(raw_times):
        if i == 0:
            pred_aggregated_series.append({
                "time": current_time.strftime("%H:%M"),
                "value": 0,
            })
            continue

        prev_time = raw_times[i - 1]

        total_pred = (
            db.query(func.sum(pv_prediction.pv_output))
            .filter(
                pv_prediction.station_id == station_id,
                pv_prediction.forecast_time >= prev_time,
                pv_prediction.forecast_time < current_time,
            )
            .scalar()
        ) or 0

        pred_aggregated_series.append({
            "time": current_time.strftime("%H:%M"),
            "value": round(total_pred, 2),
        })

    return {
        "label": "Electric Current",
        "unit": "kW",
        "series": [
            {
                "name": "Actual (Raw Diff)",
                "data": raw_series,
            },
            {
                "name": "Actual (Smoothed Hourly)",
                "data": smoothed_series,
            },
            {
                "name": "Prediction",
                "data": pred_series,
            },
            {
                "name": "Prediction (Aggregated)",
                "data": pred_aggregated_series,
            },
        ],
    }

# -------------------- Weather graph --------------------
def get_weather_graph(
    db: Session,
    station_id: int,
    target_date: str,
    metric: str,
):
    column = METRIC_COLUMN_MAP.get(metric)

    if not column:
        return {
            "label": metric,
            "unit": "",
            "data": [],
        }

    start_dt = datetime.fromisoformat(target_date)
    end_dt = start_dt + timedelta(days=1)

    rows = (
        db.query(
            weather_db.recorded,
            getattr(weather_db, column),
        )
        .filter(
            weather_db.station_id == station_id,
            weather_db.recorded >= start_dt,
            weather_db.recorded < end_dt,
        )
        .order_by(weather_db.recorded)
        .all()
    )

    return {
        "label": metric,
        "unit": "",
        "data": [
            {
                "time": r.recorded.strftime("%H:%M"),
                "value": r[1],
            }
            for r in rows
        ],
    }
