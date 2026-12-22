from pathlib import Path
import sqlite3
import sys

from flask import Flask, jsonify, send_from_directory, render_template

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from config import DB_PATH

app = Flask(__name__)

@app.route("/styles.css")
def styles():
    return send_from_directory('.', 'styles.css')

@app.route('/')
def dashboard():
    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row
        latest = connection.execute("""
            SELECT
                datetime(timestamp, 'unixepoch', 'localtime') AS recorded_at,
                cpu_temp,
                cpu_usage,
                mem_perc,
                disk_perc
            FROM system_health
            ORDER BY timestamp DESC
            LIMIT 1
        """).fetchone()

    return render_template('dash.html', latest=dict(latest) if latest else None)


@app.route("/api/health")
def health():
    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row
        row = connection.execute(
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

    return jsonify([dict(r) for r in row])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    # Occasionally refreshes on its own if the browser supports it
    

