# Raspberry Pi System Health, Log & Storage Monitor
# Starter template - replace the TODO sections when building a buyer delivery.

import time
import sqlite3
import shutil
import psutil
from pathlib import Path

# Change as needed to the user specifications
DB_PATH = Path.home() / "system_health.db" if not Path("/home/masyman266/system_health.db").exists() else Path("/home/masyman266/system_health.db") # Path to the SQLite database file for storing system health data; 

                                                    
INTERVAL = 60 # Interval seconds for collecting system health data
TEMP_LIMIT_C = 75
DISK_LIMIT_PERCENT = 85

def read_cpu_temperature():
    temp_path = Path("/sys/class/thermal/thermal_zone0/temp")

    try:
        millidegrees = int(temp_path.read_text().strip())
        return round(millidegrees / 1000.0, 1)
    except (FileNotFoundError, ValueError):
        return None

def collect_health():

    disk = shutil.disk_usage("/")

    return {
        "timestamp": int(time.time()),
        "cpu_temp": read_cpu_temperature(),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "mem_perc": psutil.virtual_memory().percent,
        "disk_perc": round(disk.used / disk.total * 100, 1)
    }

def init_db(connection):

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS system_health (
            timestamp INTEGER PRIMARY KEY,
            cpu_temp REAL,
            cpu_usage REAL,
            mem_perc REAL,
            disk_perc REAL
        )
        """
    )

def save_health(connection, health_data):
    try:
        connection.execute(
            """
            INSERT INTO system_health (timestamp, cpu_temp, cpu_usage, mem_perc, disk_perc)
            VALUES (:timestamp, :cpu_temp, :cpu_usage, :mem_perc, :disk_perc)
            """,
            health_data
        )
        connection.commit()
    except sqlite3.Error as e:
        print(f"An error occurred while saving health data: {e}")
        connection.rollback()

def check_alerts(health_data):
    alerts = []
    if health_data["cpu_temp"] is not None and health_data["cpu_temp"] > TEMP_LIMIT_C:
        alerts.append(f"CPU temperature is high: {health_data['cpu_temp']}°C")
    if health_data["disk_perc"] > DISK_LIMIT_PERCENT:
        alerts.append(f"Disk usage is high: {health_data['disk_perc']}%")
    return alerts

Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)

def main():
    connection = sqlite3.connect(DB_PATH)
    init_db(connection)
    try:
        while True:
            health_data = collect_health()
            save_health(connection, health_data)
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
