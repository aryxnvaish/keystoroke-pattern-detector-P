# Keylogger Pattern Detector System (Python)

## Setup

1. Create venv (optional) and install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the system:

```bash
python main.py
```

3. View alerts:

- http://localhost:5000/alerts

## Config

- `config.py` has `WINDOW_SIZE`, `THRESHOLD`, `ANALYSIS_INTERVAL_SEC`, `DASHBOARD_PORT`.

## Files

- `keystroke_collector.py`: Collects keystrokes using pynput.
- `pattern_detector.py`: Sliding window analysis to detect repeated patterns.
- `alert_system.py`: Helpers to write/read alerts.
- `dashboard.py`: Flask endpoint serving alerts.
- `main.py`: Orchestrates listener, analyzer thread, and dashboard.

## Notes

- Requires desktop access and permissions for keyboard hooks.
- Logs are appended to `logs/keystroke_logs.json`.
- Alerts are appended to `alerts/alerts.json`.
