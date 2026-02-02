import os
import sys
from datetime import date, timedelta

# ======================
# SET PROJECT PATH
# ======================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE_DIR)

# ======================
# IMPORT BACKUP TASKS
# ======================
from scripts.backup_weather_db_to_s3 import backup_weather_db_by_date
from scripts.backup_weather_forecast_to_s3 import backup_weather_forecast_by_date
from scripts.backup_pv_prediction_to_s3 import backup_pv_prediction_to_s3
from scripts.backup_raw_data_to_s3 import backup_raw_data


def run_daily_backup(target_date: date):
    print("===================================")
    print(f" START DAILY BACKUP : {target_date}")
    print("===================================")

    backup_weather_db_by_date(target_date)
    backup_weather_forecast_by_date(target_date)
    backup_pv_prediction_to_s3(target_date)
    backup_raw_data(target_date)

    print("===================================")
    print(" ✅📦BACKUP FINISHED SUCCESSFULLY ")
    print("===================================")


if __name__ == "__main__":
    """
    ใช้งาน:
    python scripts/run_daily_backup.py
    python scripts/run_daily_backup.py 2025-12-01
    """

    if len(sys.argv) == 2:
        target_date = date.fromisoformat(sys.argv[1])
    else:
        # default = backup ของเมื่อวาน (เหมาะกับ cron)
        target_date = date.today() - timedelta(days=1)

    run_daily_backup(target_date)
