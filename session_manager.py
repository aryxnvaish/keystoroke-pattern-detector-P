import atexit
import os
import threading
import time
from typing import Optional

LOG_DIR = 'logs'
ALERT_DIR = 'alerts'
LOG_FILE = os.path.join(LOG_DIR, 'keystroke_logs.json')
ALERT_FILE = os.path.join(ALERT_DIR, 'alerts.json')

_session_lock = threading.Lock()
_session_id: Optional[str] = None
_atexit_registered = False


def _ensure_dirs():
	os.makedirs(LOG_DIR, exist_ok=True)
	os.makedirs(ALERT_DIR, exist_ok=True)


def _clear_state():
	for path in (LOG_FILE, ALERT_FILE):
		try:
			if os.path.exists(path):
				os.remove(path)
		except OSError:
			# Ignore cleanup issues; session will still reset next run.
			pass


def start_session() -> str:
	"""
	Create a new in-memory session and wipe any prior keystroke/alert files.
	"""
	global _session_id, _atexit_registered
	with _session_lock:
		if _session_id:
			return _session_id
		_ensure_dirs()
		_clear_state()
		_session_id = f"session-{int(time.time())}"
		if not _atexit_registered:
			atexit.register(end_session)
			_atexit_registered = True
		return _session_id


def end_session():
	"""
	Flush data for the active session. Called automatically on interpreter exit.
	"""
	global _session_id
	with _session_lock:
		if not _session_id:
			return
		_clear_state()
		_session_id = None


def get_session_id() -> Optional[str]:
	with _session_lock:
		return _session_id

