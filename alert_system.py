import json
import os
import time
from threading import Lock

ALERT_DIR = 'alerts'
ALERT_FILE = os.path.join(ALERT_DIR, 'alerts.json')

_alert_lock = Lock()


def ensure_alerts_dir():
	os.makedirs(ALERT_DIR, exist_ok=True)


def write_alert(alert: dict):
	ensure_alerts_dir()
	with _alert_lock:
		with open(ALERT_FILE, 'a', encoding='utf-8') as f:
			f.write(json.dumps(alert) + "\n")


def read_alerts(limit: int = None):
	ensure_alerts_dir()
	alerts = []
	if not os.path.exists(ALERT_FILE):
		return alerts
	with open(ALERT_FILE, 'r', encoding='utf-8') as f:
		for line in f:
			line = line.strip()
			if not line:
				continue
			try:
				alerts.append(json.loads(line))
			except json.JSONDecodeError:
				continue
	if limit is not None:
		alerts = alerts[-limit:]
	return alerts
