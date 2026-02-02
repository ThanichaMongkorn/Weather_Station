# api/test_callapi.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.deps import get_db
from service.raw_data_service import fetch_and_save_raw_data

router = APIRouter()

@router.get("/billing/raw-data/save")
async def save_raw_data(year: int, month: int, db: Session = Depends(get_db)):
    try:
        return await fetch_and_save_raw_data(year, month, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



# @router.get("/billing/raw-data/save")
# async def save_raw_data(
#     year: int,
#     month: int,
#     db: Session = Depends(get_db)
# ):
    
#     async with httpx.AsyncClient(timeout=30) as client:
#         res = await client.get(
#             f"{EXTERNAL_API_BASE}/billing/unit",
#             params={"year": year, "month": month}
#         )
#         res.raise_for_status()

#     data = res.json()
#     ppa_list = data.get("ppa_data", [])
#     if not ppa_list:
#         raise HTTPException(404, "No ppa_data found")

#     inserted = 0
#     skipped = 0

#     for ppa in ppa_list:
#         if ppa.get("ppa_name") != TARGET_PPA_NAME:
#             continue

#         for meter in ppa.get("power_meter_data", []):
#             if meter.get("meter_id") != TARGET_METER_ID:
#                 continue

#             for item in meter.get("raw_data", []):
#                 try:
#                     ts = datetime.fromisoformat(
#                         item["timestamp"].replace("Z", "+00:00")
#                     ).replace(tzinfo=None)

#                     unit = item.get("unit")
#                     if unit is None:
#                         skipped += 1
#                         continue

#                     record = raw_data(
#                         station_id=STATION_ID,
#                         timestamp=ts,
#                         pv_unit=unit
#                     )

#                     db.merge(record)
#                     db.flush()   # ⭐ สำคัญมาก
#                     inserted += 1

#                 except Exception:
#                     db.rollback()  # rollback เฉพาะ record นี้
#                     skipped += 1
#                     continue

#     db.commit()

#     return {
#         "status": "success",
#         "inserted_rows": inserted,
#         "skipped_rows": skipped
#     }


# @router.get("/billing/unit")
# async def get_billing_unit(year: int, month: int):
#     try:
#         async with httpx.AsyncClient(timeout=20) as client:
#             res = await client.get(
#                 f"{EXTERNAL_API_BASE}/billing/unit",
#                 params={"year": year, "month": month}
#             )
#             res.raise_for_status()

#         return res.json()

#     except Exception as e:
#         raise HTTPException(status_code=502, detail=str(e))

# @router.get("/billing/unit")
# async def get_billing_unit(year: int, month: int):
#     url = f"{EXTERNAL_API_BASE}/billing/unit"
#     params = {
#         "year": year,
#         "month": month
#     }

#     try:
#         async with httpx.AsyncClient(timeout=10) as client:
#             response = await client.get(url, params=params)
#             response.raise_for_status()

#         return {
#             "source": "external_api",
#             "request": params,
#             "data": response.json()
#         }

#     except httpx.RequestError as e:
#         raise HTTPException(status_code=502, detail=str(e))
