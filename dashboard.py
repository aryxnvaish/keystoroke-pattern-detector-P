from flask import Flask, jsonify, render_template_string
from alert_system import read_alerts
from session_manager import get_session_id

app = Flask(__name__)


@app.route('/')
def dashboard():
	session_id = get_session_id() or 'inactive'
	return render_template_string(
		"""
		<!DOCTYPE html>
		<html lang="en">
		<head>
			<meta charset="UTF-8" />
			<title>Key Pattern Dashboard</title>
			<style>
				body { font-family: Arial, sans-serif; margin: 2rem; background: #f4f4f4; }
				h1 { margin-bottom: 0.5rem; }
				#session { color: #555; margin-bottom: 1rem; }
				table { width: 100%; border-collapse: collapse; background: #fff; }
				th, td { padding: 0.5rem; border: 1px solid #ddd; text-align: left; }
				tbody tr:nth-child(even) { background: #fafafa; }
			</style>
		</head>
		<body>
			<h1>Key Pattern Dashboard</h1>
			<div id="session">Session: {{ session_id }}</div>
			<table>
				<thead>
					<tr>
						<th>Timestamp</th>
						<th>Pattern</th>
						<th>Count</th>
					</tr>
				</thead>
				<tbody id="alert-body">
					<tr><td colspan="3">Loading...</td></tr>
				</tbody>
			</table>
			<script>
				async function fetchAlerts() {
					try {
						const res = await fetch('/alerts');
						const data = await res.json();
						const tbody = document.getElementById('alert-body');
						if (!data.length) {
							tbody.innerHTML = '<tr><td colspan="3">No alerts yet</td></tr>';
							return;
						}
						tbody.innerHTML = data.map(alert => {
							const ts = new Date(alert.timestamp * 1000).toLocaleString();
							return `<tr><td>${ts}</td><td>${alert.pattern.join(', ')}</td><td>${alert.count}</td></tr>`;
						}).join('');
					} catch (err) {
						console.error(err);
					}
				}
				fetchAlerts();
				setInterval(fetchAlerts, 2000);
			</script>
		</body>
		</html>
		""",
		session_id=session_id,
	)


@app.route('/alerts')
def get_alerts():
	alerts = read_alerts()
	return jsonify(alerts)


if __name__ == '__main__':
	app.run(port=5000)
