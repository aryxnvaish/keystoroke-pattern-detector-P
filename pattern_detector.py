import json
import time
import os
from collections import deque, defaultdict
from threading import Lock
from typing import Deque, Dict, Tuple
from config import WINDOW_SIZE, THRESHOLD

LOG_DIR = 'logs'
ALERT_DIR = 'alerts'
LOG_FILE = os.path.join(LOG_DIR, 'keystroke_logs.json')
ALERT_FILE = os.path.join(ALERT_DIR, 'alerts.json')

_alert_lock = Lock()


def _ensure_dirs():
	os.makedirs(ALERT_DIR, exist_ok=True)


def analyze_patterns():
	_ensure_dirs()
	# Read all logs safely; ignore malformed lines
	logs = []
	if not os.path.exists(LOG_FILE):
		return
	with open(LOG_FILE, 'r', encoding='utf-8') as f:
		for line in f:
			line = line.strip()
			if not line:
				continue
			try:
				logs.append(json.loads(line))
			except json.JSONDecodeError:
				continue

	window: Deque[str] = deque(maxlen=WINDOW_SIZE)
	pattern_counts: Dict[Tuple[str, ...], int] = defaultdict(int)

	for event in logs:
		key_repr = str(event.get('key'))
		window.append(key_repr)
		if len(window) == WINDOW_SIZE:
			pattern = tuple(window)
			pattern_counts[pattern] += 1
			if pattern_counts[pattern] >= THRESHOLD:
				alert = {
					"timestamp": time.time(),
					"pattern": list(pattern),
					"count": pattern_counts[pattern]
				}
				with _alert_lock:
					with open(ALERT_FILE, 'a', encoding='utf-8') as af:
						af.write(json.dumps(alert) + "\n")
				print("Alert generated:", alert)
