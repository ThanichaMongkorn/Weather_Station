
from fastapi import FastAPI
from api.station import router as station_router
from api.weather_db import router as weather_router
from api.pv_prediction import router as pv_prediction_router
from api.raw_data import router as raw_data_router
from api.test_callapi import router as test_callapi_router
from api.weather_forecast import router as weather_forecast_router
from routers.graph import router as graph_router 
from routers.authorities import router as authorities_router

from api import backup

from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi import _rate_limit_exceeded_handler
from core.rate_limit import limiter

from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Weather API")

# attach limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

app.include_router(backup.router)
app.include_router(authorities_router)

# routers
app.include_router(station_router, prefix="/station", tags=["Station"])
app.include_router(weather_router, prefix="/weather_db", tags=["Weather DB"])
app.include_router(pv_prediction_router, prefix="/pv_prediction", tags=["PV Prediction"])
app.include_router(raw_data_router)
app.include_router(weather_forecast_router)
app.include_router(graph_router)
app.include_router(authorities_router)


app.include_router(
    test_callapi_router,
    prefix="/api",
    tags=["External API"]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # frontend ของคุณ
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok"}
