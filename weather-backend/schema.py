from pydantic import BaseModel
from datetime import date, datetime
from typing import List

class stationcreate(BaseModel):
    # station_id: int
    station_name: str
    latitude: float
    longitude: float
    installed_date: date    
    
class weather_dbcreate(BaseModel):
    station_id: int
    recorded: datetime
    air_temp: float
    humidity: float
    air_pressure: float
    rainfall: float
    wind_speed: float
    wind_direction: str
    wind_direction_num: float
    light_lux: float
    solar_temp: float
    
class weatherResponse(weather_dbcreate):
    class Config:
        orm_mode = True
    
class weather_forecastcreate(BaseModel):
    station_id: int
    recorded: datetime
    forecast_time: datetime
    air_temp: float
    humidity: float
    air_pressure: float
    rainfall: float
    wind_speed: float
    wind_direction: str
    wind_direction_num: float
    light_lux: float

class weather_forecastResponse(weather_forecastcreate):
    class Config:
        orm_mode = True
    
class pv_predictioncreate(BaseModel):
    station_id:int
    forecast_time: datetime
    pv_output: float
    
class pv_predictionResponse(pv_predictioncreate):
    class Config:
        orm_mode = True
    
class raw_datacreate(BaseModel):
    station_id: int
    timestamp: datetime
    pv_unit: float

class RawDataResponse(raw_datacreate):
    class Config:
        orm_mode = True
    
class RawItem(BaseModel):
    timestamp: datetime
    unit: float
    
class ExternalRawData(BaseModel):
    building_name: str
    raw_data: List[RawItem]

class authoritiescreate(BaseModel):
    employee_id: int
    employee_name: str
    password: str
