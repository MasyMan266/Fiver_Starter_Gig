from pathlib import Path
import sqlite3
from flask import Flask, jsonify, send_from_directory
from Raspberry_Pi_Health_Monitor import DB_PATH

app = Flask(__name__)

@app.route("/styles.css")
def styles():
    return send_from_directory('.', 'styles.css')

@app.route('/')
def dashboard():
    return send_from_directory('.', 'dash.html')


@app.route("/api/health")
def health():
    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """
            SELECT
                datetime(timestamp, 'unixepoch', 'localtime') AS recorded_at,
                cpu_temp,
                cpu_usage,
                mem_perc,
                disk_perc
            FROM system_health
            ORDER BY timestamp DESC
            LIMIT 100
                """
        ).fetchall()

    return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

