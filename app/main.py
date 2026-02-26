from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()
DASHBOARD_HTML = '''<!DOCTYPE html>
<html><head><title>Wembassy Metrics</title>
<style>body{font-family:system-ui;margin:40px}.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.card{background:#f5f5f5;padding:20px;border-radius:8px}.value{font-size:32px;font-weight:bold;color:#333}.label{color:#666}</style></head>
<body><h1>Wembassy Agency Metrics</h1><div class="metrics">
<div class="card"><div class="value">$5,000</div><div class="label">Current MRR</div></div>
<div class="card"><div class="value">$50k</div><div class="label">Pipeline</div></div>
<div class="card"><div class="value">4</div><div class="label">Active Projects</div></div>
<div class="card"><div class="value">3</div><div class="label">Active Retainers</div></div>
</div></body></html>'''
@app.get("/", response_class=HTMLResponse)
def dashboard():
    return DASHBOARD_HTML