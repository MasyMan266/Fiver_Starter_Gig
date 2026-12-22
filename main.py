# Raspberry Pi System Health, Log & Storage Monitor
# Starter template - replace the TODO sections when building a buyer delivery.

import time
import sqlite3
from pathlib import Path
from config import DB_PATH, INTERVAL
from tools import collect_health, init_db, save_health, check_alerts

Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)

def main():
    connection = sqlite3.connect(DB_PATH)
    init_db(connection)
    print(f"Monitoring started. Saving readings to {DB_PATH}")
    try:
        while True:
            health_data = collect_health()
            save_health(connection, health_data)
            print(f"Saved reading: {health_data}")
            alerts = check_alerts(health_data)
            for alert in alerts:
                print(f"ALERT: {alert}")
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("Monitoring stopped by user.")
    finally:
        connection.close()

if __name__ == "__main__":
    main()
