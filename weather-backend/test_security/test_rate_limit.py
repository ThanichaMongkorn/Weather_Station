import requests

url = "http://127.0.0.1:8000/station/"

# test get 3 times within rate limit
# for i in range(5):
#     r = requests.get(url)
#     print(i+1, r.status_code, r.json() if r.status_code != 429 else "Rate limit exceeded")


# test post 10 times within rate limit
for i in range(15):
    r = requests.post(url, json={
        "station_name": f"Station {i+1}",
        "latitude": 13.7563,
        "longitude": 100.5018,
        "installed_date": "2024-01-01"
    })
    
    try:
        data = r.json()
    except Exception:
        data = r.text  # fallback ถ้า response ไม่ใช่ JSON

    print(i+1, r.status_code, data)

    