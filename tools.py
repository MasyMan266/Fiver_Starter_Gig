import shutil
from pathlib import Path
import time
import sqlite3
import psutil
from datetime import datetime
from config import TEMP_LIMIT_C, DISK_LIMIT_PERCENT, DB_PATH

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

    rows = connection.execute(
        "SELECT timestamp FROM system_health"
    ).fetchall()

    for (stored_timestamp,) in rows:
        try:
            int(stored_timestamp)
            continue
        except (TypeError, ValueError):
            try:
                epoch = int(datetime.fromisoformat(str(stored_timestamp)).timestamp())
            except ValueError:
                continue

            connection.execute(
                "UPDATE system_health SET timestamp = ? "
                "WHERE timestamp = ?",
                (epoch, stored_timestamp),
            )

    connection.commit()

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