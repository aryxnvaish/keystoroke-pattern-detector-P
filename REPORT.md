# Keylogger Pattern Detector – Report

## Purpose
Monitor keystrokes, detect repetitive sliding-window patterns typical of automation/brute-force/keylogger behavior, and expose alerts via an HTTP endpoint.

## Architecture and Data Flow
1. Keystroke collection (keystroke_collector.py) writes JSONL events to logs/keystroke_logs.json
2. Pattern analysis (pattern_detector.py) scans logs with a sliding window and appends alerts to alerts/alerts.json when counts cross thresholds.
3. Flask dashboard (dashboard.py) serves GET /alerts with all alerts.
4. main.py orchestrates listener, analyzer thread, and dashboard.
5. config.py holds WINDOW_SIZE, THRESHOLD, ANALYSIS_INTERVAL_SEC, DASHBOARD_PORT.

## Data Schemas
- Keystroke event (JSONL): {"timestamp": 1726084951.421, "key": "'a'"}
- Alert (JSONL): {"timestamp": 1726084963.112, "pattern": ["'a'","'b'","'c'","'a'","'b'"], "count": 3}
- /alerts response (JSON array of Alert objects)

## Detection Logic
- Maintain deque of size WINDOW_SIZE over incoming keys.
- For each full window, count its occurrence.
- When count >= THRESHOLD, write alert with timestamp, pattern, and count.

## Tuning
- WINDOW_SIZE: smaller = sensitive; larger = specific.
- THRESHOLD: lower = more alerts; higher = stricter.
- ANALYSIS_INTERVAL_SEC: frequency of analysis; reduce for near real-time.

## Outputs
- logs/keystroke_logs.json (append-only JSONL of key events)
- alerts/alerts.json (append-only JSONL of alerts)
- HTTP GET /alerts  aggregated alerts JSON

## Verification Steps
1. Run: pip install -r requirements.txt; python main.py
2. Type keys to populate logs.
3. Wait ~ANALYSIS_INTERVAL_SEC seconds.
4. Open http://127.0.0.1:5000/alerts to view alerts.

## Troubleshooting
- IndentationError: ensure blocks are consistently indented with tabs in all modules.
- No alerts: increase repetition, lower THRESHOLD, or reduce WINDOW_SIZE; confirm logs are being written.
- 404 on /: expected; use /alerts.
