import signal
import threading
import time
from keystroke_collector import start_listener
from pattern_detector import analyze_patterns
from dashboard import app
from config import ANALYSIS_INTERVAL_SEC, DASHBOARD_PORT
from session_manager import end_session, start_session


def periodic_analysis():
	while True:
		analyze_patterns()
		time.sleep(ANALYSIS_INTERVAL_SEC)


def _register_signal_handlers():
	def _shutdown_handler(signum, frame):
		end_session()
		raise SystemExit(0)

	for sig_name in ("SIGINT", "SIGTERM"):
		sig = getattr(signal, sig_name, None)
		if sig is not None:
			signal.signal(sig, _shutdown_handler)


def main():
	start_session()
	_register_signal_handlers()
	threading.Thread(target=start_listener, daemon=True).start()
	threading.Thread(target=periodic_analysis, daemon=True).start()
	try:
		app.run(port=DASHBOARD_PORT)
	finally:
		end_session()


if __name__ == '__main__':
	main()
