from pynput import keyboard
import time
import json
import os
from threading import Lock

LOG_DIR = 'logs'
LOG_FILE = os.path.join(LOG_DIR, 'keystroke_logs.json')

_file_lock = Lock()


def _ensure_dirs():
	os.makedirs(LOG_DIR, exist_ok=True)


def on_press(key):
	_ensure_dirs()
	entry = {"timestamp": time.time(), "key": str(key)}
	with _file_lock:
		with open(LOG_FILE, 'a', encoding='utf-8') as f:
			f.write(json.dumps(entry) + "\n")


def start_listener():
	_ensure_dirs()
	with keyboard.Listener(on_press=on_press) as listener:
		listener.join()
