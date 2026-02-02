from sqlalchemy import Column, ForeignKey, ForeignKeyConstraint, Integer, String, Float, DateTime , Date
from database import Base
from datetime import date, datetime

class station(Base):
    __tablename__ = "station"
    
    station_id = Column(Integer, primary_key=True)
    station_name = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    installed_date = Column(Date, nullable=False)
    
class weather_db(Base):
    __tablename__ = "weather_db"

    station_id = Column(Integer, ForeignKey("station.station_id"), primary_key=True)
    recorded = Column(DateTime, primary_key=True, default=datetime.utcnow)
    air_temp = Column(Float)
    humidity = Column(Float)
    air_pressure = Column(Float)
    rainfall = Column(Float)
    wind_speed = Column(Float)
    wind_direction = Column(String)
    wind_direction_num = Column(Float)
    light_lux = Column(Float)
    solar_temp = Column(Float)
    
class weather_forecast(Base):
    __tablename__ = "weather_forecast"
    
    station_id = Column(Integer, ForeignKey("station.station_id"), primary_key=True)
    recorded = Column(DateTime, default=datetime.utcnow)
    forecast_time = Column(DateTime, primary_key=True)
    air_temp = Column(Float)
    humidity = Column(Float)
    air_pressure = Column(Float)
    rainfall = Column(Float)
    wind_speed = Column(Float)
    wind_direction = Column(String)
    wind_direction_num = Column(Float)
    light_lux = Column(Float)
    
class pv_prediction(Base):
    __tablename__ = "pv_prediction"
    
    station_id = Column(Integer, ForeignKey("station.station_id"), primary_key=True)
    forecast_time = Column(DateTime, primary_key=True)
    pv_output = Column(Float)
    
    # __table_args__ = (
    #     ForeignKeyConstraint(
    #         ["station_id", "forecast_time"],
    #         ["weather_forecast.station_id", "weather_forecast.forecast_time"],
    #         ondelete="CASCADE"
    #     ),
    # )

class raw_data(Base):
    __tablename__ = "raw_data"
    
    station_id = Column(Integer, ForeignKey("station.station_id"), primary_key=True)
    timestamp = Column(DateTime, primary_key=True)
    pv_unit = Column(Float)
    
class authorities(Base):
    __tablename__ = "authorities"
    
    employee_id = Column(Integer, primary_key=True)
    employee_name = Column(String, nullable=False)
    password = Column(String, nullable=False)
