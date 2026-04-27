from flask import Flask, jsonify, render_template_string, request
from config import MONITOR_PATH
from utils import count_files
from monitor import change_log, file_change_count, get_recent_changes

app = Flask(__name__)

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>FIM Dashboard</title>
  <style>
    :root {
      --bg: #212121;
      --panel: #2f2f2f;
      --panel-2: #343541;
      --border: #4b4b4b;
      --text: #ececec;
      --muted: #a1a1aa;
      --accent: #10a37f;
      --hover: #3a3a3a;
      --shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
    }

    * {
      box-sizing: border-box;
    }

    html, body {
      height: 100%;
      margin: 0;
      font-family: Inter, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
    }

    body {
      padding: 24px;
    }

    .dashboard-container {
      display: flex;
      flex-direction: column;
      min-height: calc(100vh - 48px);
      max-width: 1400px;
      margin: 0 auto;
      gap: 20px;
    }

    .header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 4px;
    }

    .header h1 {
      margin: 0;
      font-size: 2rem;
      font-weight: 700;
      color: var(--text);
      letter-spacing: -0.02em;
    }

    .card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px 24px;
      box-shadow: var(--shadow);
    }

    /* KPI cards only */
    .kpi-card {
      transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease, background 0.25s ease;
      cursor: default;
    }

    .kpi-card:hover {
      transform: translateY(-4px);
      background: var(--hover);
      border-color: #666;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.35);
    }

    .card h2 {
      margin: 0 0 10px;
      font-size: 0.95rem;
      font-weight: 600;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .card p {
      margin: 0;
      font-size: 1.8rem;
      font-weight: 700;
      color: var(--text);
      word-break: break-word;
    }

    /* Row 1: monitored path full width */
    .path-row {
      display: flex;
      width: 100%;
    }

    .path-card {
      width: 100%;
    }

    .path-card p {
      font-size: 1rem;
      font-weight: 500;
      color: #d4d4d8;
      margin-top: 6px;
    }

    /* Row 2: two equal KPI cards */
    .kpi-row {
      display: flex;
      gap: 20px;
      width: 100%;
    }

    .kpi-row .kpi-card {
      flex: 1;
      min-width: 0;
    }

    /* Log area fills rest of page */
    .log-card {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      background: var(--panel-2);
      border: 1px solid var(--border);
      border-radius: 16px;
      box-shadow: var(--shadow);
      min-height: 300px;
    }

    .log-header {
      padding: 20px 24px 14px;
      border-bottom: 1px solid var(--border);
      background: rgba(255, 255, 255, 0.02);
    }

    .log-header h2 {
      margin: 0;
      font-size: 1rem;
      font-weight: 600;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .log-body {
      flex: 1;
      overflow-y: auto;
      padding: 8px 24px 16px;
    }

    .log-entry {
      padding: 14px 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }

    .log-entry:last-child {
      border-bottom: none;
    }

    .timestamp {
      color: var(--accent);
      font-size: 0.85rem;
      font-weight: 600;
      margin-bottom: 6px;
    }

    .log-message {
      color: var(--text);
      font-size: 0.98rem;
      line-height: 1.5;
      word-break: break-word;
    }

    .suspicious {
      background: rgba(239, 68, 68, 0.1);
      border-left: 4px solid var(--accent);
      padding-left: 12px;
      margin-left: -12px;
    }

    .mark-read-btn {
      background: var(--accent);
      color: white;
      border: none;
      padding: 6px 12px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.8rem;
      margin-top: 8px;
      transition: background 0.2s ease;
    }

    .mark-read-btn:hover {
      background: #0d8a6a;
    }

    .empty-state {
      color: var(--muted);
      font-size: 0.95rem;
      padding: 8px 0;
    }

    /* Responsive */
    @media (max-width: 768px) {
      body {
        padding: 16px;
      }

      .dashboard-container {
        min-height: calc(100vh - 32px);
        gap: 16px;
      }

      .header h1 {
        font-size: 1.5rem;
      }

      .kpi-row {
        flex-direction: column;
      }

      .card p {
        font-size: 1.5rem;
      }

      .path-card p {
        font-size: 0.95rem;
      }
    }
  </style>
</head>
<body>
  <div class="dashboard-container">
    <!-- Header -->
    <div class="header">
      <h1>File Integrity Monitoring</h1>
    </div>

    <!-- Row 1: Monitored Path -->
    <div class="path-row">
      <div class="card kpi-card path-card">
        <h2>Monitored Path</h2>
        <p id="monitored-path">{{MONITOR_PATH}}</p>
      </div>
    </div>

    <!-- Row 2: KPI Cards -->
    <div class="kpi-row">
      <div class="card kpi-card">
        <h2>Total Files</h2>
        <p id="total-files">-</p>
      </div>

      <div class="card kpi-card">
        <h2>Total File Changes</h2>
        <p id="file-changes">-</p>
      </div>
    </div>

    <!-- Remaining Body: Log -->
    <div class="log-card">
      <div class="log-header">
        <h2>Recent File Change Log</h2>
      </div>
      <div class="log-body" id="log"></div>
    </div>
  </div>

  <script>
    const pathElement = document.getElementById('monitored-path');
    pathElement.textContent = '{{MONITOR_PATH}}';

    async function markRead(changeId) {
      try {
        await fetch('/api/mark_read/' + changeId, { method: 'POST' });
        refresh();
      } catch (error) {
        console.error('Failed to mark as read:', error);
      }
    }

    async function refresh() {
      try {
        const response = await fetch('/api/status');
        const data = await response.json();

        document.getElementById('total-files').textContent = data.totalFiles;
        document.getElementById('file-changes').textContent = data.fileChangeCount;

        const logElement = document.getElementById('log');
        logElement.innerHTML = '';

        if (!data.recentChanges || data.recentChanges.length === 0) {
          logElement.innerHTML = '<p class="empty-state">No file events detected yet.</p>';
          return;
        }

        data.recentChanges.slice().reverse().forEach((entry, i) => {
          const row = document.createElement('div');
          row.className = 'log-entry';
          if (entry.suspicious) {
            row.classList.add('suspicious');
          }
          const originalIndex = data.recentChanges.length - 1 - i;
          row.innerHTML = `
            <div class="timestamp">${entry.time}</div>
            <div class="log-message">${entry.message}</div>
            ${entry.suspicious && !entry.read ? `<button class="mark-read-btn" onclick="markRead(${originalIndex})">Mark as Read</button>` : ''}
          `;
          logElement.appendChild(row);
        });
      } catch (error) {
        console.error('Failed to refresh dashboard:', error);
      }
    }

    refresh();
    setInterval(refresh, 2000);
  </script>
</body>
</html>"""

HTML_TEMPLATE = HTML_TEMPLATE.replace("{{MONITOR_PATH}}", MONITOR_PATH)


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/api/status')
def api_status():
    return jsonify({
        'totalFiles': count_files(MONITOR_PATH),
        'fileChangeCount': file_change_count,
        'recentChanges': get_recent_changes(),
    })


@app.route('/api/mark_read/<int:index>', methods=['POST'])
def mark_read(index):
    if 0 <= index < len(change_log):
        change_log[index]['read'] = True
    return jsonify({'success': True})


def run_dashboard(host='127.0.0.1', port=5000):
    app.run(host=host, port=port, debug=False, use_reloader=False)
