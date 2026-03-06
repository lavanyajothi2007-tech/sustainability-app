<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SustainWatch – Visual Preview</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@400;600;700;800&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<style>
:root {
  --bg:#f0f4f0; --surface:#fff; --border:#d0ddd0;
  --green:#1a7a3a; --green-lt:#2ea854; --green-dim:#cce8d4;
  --amber:#c47c00; --amber-lt:#fff3cd;
  --red:#c0392b; --red-lt:#fde8e6;
  --blue:#1a5fa8; --blue-lt:#dbeafe;
  --text:#1a2a1a; --text2:#4a6050; --text3:#7a9080;
  --mono:'DM Mono',monospace; --sans:'Syne',sans-serif;
  --nav-w:220px; --r:10px;
  --shadow:0 2px 12px rgba(0,60,20,.08);
  --shadow-lg:0 8px 32px rgba(0,60,20,.14);
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--sans);background:#1a1a2e;color:var(--text);min-height:100vh}

/* ── OUTER SHELL ── */
.shell{max-width:1300px;margin:0 auto;padding:30px 20px}
.shell-title{
  text-align:center;font-size:1.5rem;font-weight:800;
  color:#fff;letter-spacing:.05em;margin-bottom:6px;
}
.shell-sub{text-align:center;color:#aaa;font-size:.85rem;margin-bottom:28px;font-family:var(--mono)}

/* Tabs */
.tabs{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:28px}
.tab{
  padding:10px 22px;border-radius:8px;border:2px solid #444;
  background:transparent;color:#ccc;cursor:pointer;
  font-family:var(--sans);font-size:.88rem;font-weight:700;
  transition:all .2s;
}
.tab:hover{border-color:#2ea854;color:#2ea854}
.tab.active{background:#1a7a3a;border-color:#1a7a3a;color:#fff}

/* ── APP FRAME ── */
.app-frame{
  background:var(--bg);border-radius:16px;overflow:hidden;
  box-shadow:0 20px 60px rgba(0,0,0,.5);
  display:flex;min-height:680px;
}
.page{display:none;flex:1;overflow:auto}
.page.active{display:flex}

/* ── SIDEBAR ── */
.nav{
  width:var(--nav-w);background:var(--green);
  display:flex;flex-direction:column;flex-shrink:0;
}
.nav-logo{padding:24px 18px 20px;border-bottom:1px solid rgba(255,255,255,.15)}
.nav-logo .ico{font-size:1.6rem;display:block;margin-bottom:4px}
.nav-logo h1{font-size:.95rem;font-weight:800;color:#fff;line-height:1.2}
.nav-logo .tag{font-family:var(--mono);font-size:.6rem;color:rgba(255,255,255,.55);letter-spacing:.1em;text-transform:uppercase;margin-top:2px}
.nav-links{padding:14px 10px;flex:1;display:flex;flex-direction:column;gap:3px}
.nav-links a{
  display:flex;align-items:center;gap:10px;padding:9px 10px;
  border-radius:7px;color:rgba(255,255,255,.7);
  font-size:.83rem;font-weight:600;cursor:pointer;
  transition:background .15s,color .15s;text-decoration:none;
}
.nav-links a:hover,.nav-links a.active{background:rgba(255,255,255,.15);color:#fff}
.nav-links a .ic{font-size:1rem;width:20px;text-align:center}
.nav-foot{padding:14px 14px 20px;border-top:1px solid rgba(255,255,255,.15)}
.nav-user{display:flex;align-items:center;gap:9px;color:rgba(255,255,255,.8);font-size:.8rem;font-weight:600;margin-bottom:6px}
.avatar{width:28px;height:28px;border-radius:50%;background:rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center;font-size:.8rem;color:#fff;font-weight:700}

/* ── MAIN ── */
.main{flex:1;padding:28px 32px;overflow:auto}
.page-hdr{margin-bottom:22px}
.page-hdr h2{font-size:1.5rem;font-weight:800;color:var(--text);letter-spacing:-.01em}
.page-hdr p{color:var(--text2);font-size:.85rem;margin-top:3px}

/* ── ALERT ── */
.alert{display:flex;align-items:flex-start;gap:10px;padding:12px 16px;border-radius:8px;margin-bottom:8px;font-size:.84rem;font-weight:600;border-left:4px solid;animation:fadeIn .4s}
.alert-warn{background:var(--amber-lt);border-color:var(--amber);color:#7a4800}
.alert-ok{background:var(--green-dim);border-color:var(--green-lt);color:#0d4020}
.alert-danger{background:var(--red-lt);border-color:var(--red);color:#7a1a10}
@keyframes fadeIn{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:translateY(0)}}

/* ── METRIC GRID ── */
.metrics-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:16px 0}
.metric-card{
  background:var(--surface);border:1px solid var(--border);
  border-radius:var(--r);padding:16px;position:relative;overflow:hidden;
  transition:transform .15s,box-shadow .15s;
}
.metric-card:hover{transform:translateY(-2px);box-shadow:var(--shadow-lg)}
.metric-card .icon{font-size:1.5rem;margin-bottom:8px;display:block}
.metric-card .lbl{font-size:.65rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--text3);margin-bottom:3px}
.metric-card .val{font-family:var(--mono);font-size:1.6rem;font-weight:500;color:var(--text);line-height:1}
.metric-card .unit{font-size:.72rem;color:var(--text3);margin-left:2px}
.metric-card .sub{font-size:.65rem;color:var(--text3);margin-top:3px}
.bar-bg{position:absolute;bottom:0;left:0;right:0;height:4px;background:var(--border)}
.bar-fill{height:100%;border-radius:0 2px 2px 0;transition:width .6s}
.bg{background:var(--green-lt)}.ba{background:var(--amber)}.br{background:var(--red)}.bb{background:var(--blue)}

/* Score ring */
.score-wrap{display:flex;align-items:center;gap:16px}
.score-ring{position:relative;width:90px;height:90px;flex-shrink:0}
.score-ring svg{transform:rotate(-90deg)}
.score-ring .sv{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:1.3rem;font-weight:500;color:var(--green)}
.score-info h3{font-size:1rem;font-weight:800;margin-bottom:3px}
.score-info p{font-size:.75rem;color:var(--text2);max-width:200px;line-height:1.5}

/* ── CHARTS ── */
.charts-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px}
.chart-wrap{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:16px;height:220px}
.chart-wrap h4{font-size:.68rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--text3);margin-bottom:10px}
.chart-wrap canvas{max-height:168px}

/* ── CARD ── */
.card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:20px;box-shadow:var(--shadow);margin-bottom:20px}
.card-title{font-size:.7rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--text3);margin-bottom:14px}

/* ── TABLE ── */
.data-table{width:100%;border-collapse:collapse;font-size:.82rem}
.data-table th{font-size:.65rem;letter-spacing:.1em;text-transform:uppercase;color:var(--text3);font-weight:700;padding:7px 12px;border-bottom:2px solid var(--border);text-align:left}
.data-table td{padding:10px 12px;border-bottom:1px solid var(--border);font-family:var(--mono);font-size:.82rem}
.data-table tr:hover td{background:var(--bg)}
.exceed{color:var(--red);font-weight:600}

/* ── FORM ── */
.form-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:14px;margin-bottom:16px}
.form-group{display:flex;flex-direction:column;gap:5px}
label{font-size:.67rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--text2)}
input,select{padding:8px 10px;border:1.5px solid var(--border);border-radius:6px;font-family:var(--mono);font-size:.84rem;background:var(--bg);color:var(--text)}
.btn{display:inline-flex;align-items:center;gap:7px;padding:9px 18px;border-radius:7px;font-family:var(--sans);font-size:.84rem;font-weight:700;cursor:pointer;border:none;transition:all .15s}
.btn-primary{background:var(--green);color:#fff}
.btn-primary:hover{background:var(--green-lt)}
.btn-danger{background:transparent;color:var(--red);border:1.5px solid var(--red);padding:4px 10px;font-size:.75rem}

/* ── PARTNERS ── */
.partner-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin-bottom:24px}
.partner-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:18px;transition:transform .15s,box-shadow .15s}
.partner-card:hover{transform:translateY(-2px);box-shadow:var(--shadow-lg)}
.pbadge{display:inline-block;padding:2px 9px;border-radius:20px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-bottom:8px}
.p-rec{background:var(--green-dim);color:var(--green)}
.p-sup{background:var(--blue-lt);color:var(--blue)}
.p-par{background:#e0f0ff;color:#1a5fa8}
.p-pen{background:var(--amber-lt);color:var(--amber)}
.pname{font-size:.98rem;font-weight:800;margin-bottom:5px}
.pmeta{font-size:.75rem;color:var(--text2);font-family:var(--mono);line-height:1.8}
.pill{display:inline-block;padding:2px 9px;border-radius:20px;font-size:.65rem;font-weight:700}
.pill-active{background:var(--green-dim);color:var(--green)}
.pill-pending{background:var(--amber-lt);color:var(--amber)}

/* ── TIPS ── */
.tips-cat{font-size:.8rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--text2);margin:22px 0 10px;padding-bottom:5px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:7px}
.tip-list{display:flex;flex-direction:column;gap:8px}
.tip-item{display:flex;gap:12px;background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:12px 16px;font-size:.86rem;transition:border-color .15s,transform .15s}
.tip-item:hover{border-color:var(--green);transform:translateX(3px)}
.tip-num{font-family:var(--mono);font-size:.68rem;font-weight:500;color:var(--green);background:var(--green-dim);border-radius:4px;padding:2px 6px;flex-shrink:0;align-self:flex-start;margin-top:2px}

/* ── LOGIN PAGE ── */
.login-page{display:flex;min-height:680px;width:100%}
.login-left{flex:1;background:var(--green);display:flex;flex-direction:column;justify-content:center;padding:50px 40px;color:#fff;position:relative;overflow:hidden}
.login-left::before{content:'';position:absolute;width:400px;height:400px;border-radius:50%;background:rgba(255,255,255,.05);top:-100px;right:-140px}
.login-left::after{content:'';position:absolute;width:250px;height:250px;border-radius:50%;background:rgba(255,255,255,.06);bottom:-60px;left:-60px}
.ll-brand{font-size:2.2rem;font-weight:800;letter-spacing:-.02em;margin-bottom:6px;position:relative}
.ll-sub{font-size:.9rem;opacity:.7;margin-bottom:40px;letter-spacing:.04em;position:relative}
.ll-feat{display:flex;align-items:center;gap:12px;margin-bottom:14px;font-size:.88rem;opacity:.85;position:relative}
.ll-ico{width:36px;height:36px;background:rgba(255,255,255,.15);border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:1.1rem;flex-shrink:0}
.login-right{width:380px;display:flex;flex-direction:column;justify-content:center;padding:50px 40px;background:var(--surface)}
.login-right h2{font-size:1.7rem;font-weight:800;margin-bottom:5px}
.login-right .lsub{font-size:.85rem;color:var(--text2);margin-bottom:28px}
.login-fg{display:flex;flex-direction:column;gap:5px;margin-bottom:16px}
.login-fg label{font-size:.68rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--text2)}
.login-fg input{padding:11px 12px;border:1.5px solid var(--border);border-radius:8px;font-family:var(--mono);font-size:.88rem;background:var(--bg);width:100%}
.btn-login{width:100%;padding:12px;background:var(--green);color:#fff;border:none;border-radius:8px;font-family:var(--sans);font-size:.95rem;font-weight:700;cursor:pointer;margin-top:4px;transition:background .15s}
.btn-login:hover{background:var(--green-lt)}
.hint-box{margin-top:18px;padding:12px;background:var(--green-dim);border-radius:8px;font-size:.76rem;font-family:var(--mono);color:var(--text2);line-height:1.8}

/* Score formula card */
.formula-card{background:var(--green-dim);border:1px solid #b0d8bc;border-radius:var(--r);padding:20px;margin-top:24px}
.formula-code{font-family:var(--mono);font-size:.88rem;color:var(--green);background:var(--surface);border-radius:8px;padding:14px 18px;border:1px solid #b0d8bc;margin-bottom:10px;letter-spacing:.02em}
.formula-card p{font-size:.82rem;color:var(--text2);line-height:1.7}
</style>
</head>
<body>

<div class="shell">
  <div class="shell-title">🌿 SustainWatch — Live Visual Preview</div>
  <div class="shell-sub">Click each tab to see how every page looks</div>

  <div class="tabs">
    <button class="tab active" onclick="showPage('login',this)">🔐 Login</button>
    <button class="tab" onclick="showPage('dashboard',this)">📊 Dashboard</button>
    <button class="tab" onclick="showPage('monitor',this)">📈 Monitor</button>
    <button class="tab" onclick="showPage('recommendations',this)">💡 AI Tips</button>
    <button class="tab" onclick="showPage('partners',this)">🤝 Partners</button>
  </div>

  <div class="app-frame">

    <!-- ════════════════ LOGIN ════════════════ -->
    <div class="page active" id="page-login">
      <div class="login-page">
        <div class="login-left">
          <div class="ll-brand">🌿 SustainWatch</div>
          <div class="ll-sub">Smart Sustainability Monitoring for Industry</div>
          <div class="ll-feat"><div class="ll-ico">⚡</div><div>Real-time energy &amp; water tracking</div></div>
          <div class="ll-feat"><div class="ll-ico">⚠️</div><div>Automated threshold alerts</div></div>
          <div class="ll-feat"><div class="ll-ico">🤖</div><div>AI-powered reduction suggestions</div></div>
          <div class="ll-feat"><div class="ll-ico">🌱</div><div>Green Score &amp; sustainability metrics</div></div>
          <div class="ll-feat"><div class="ll-ico">🤝</div><div>Partner &amp; supplier collaboration</div></div>
        </div>
        <div class="login-right">
          <h2>Welcome back 👋</h2>
          <p class="lsub">Sign in to your sustainability dashboard</p>
          <div class="login-fg"><label>Username</label><input type="text" value="admin" readonly></div>
          <div class="login-fg"><label>Password</label><input type="password" value="green2024" readonly></div>
          <button class="btn-login" onclick="showPage('dashboard',document.querySelectorAll('.tab')[1])">Sign In →</button>
          <div class="hint-box">Demo credentials:<br>admin / green2024<br>demo&nbsp;&nbsp;/ demo123</div>
        </div>
      </div>
    </div>

    <!-- ════════════════ DASHBOARD ════════════════ -->
    <div class="page" id="page-dashboard" style="flex-direction:row">
      <nav class="nav">
        <div class="nav-logo"><span class="ico">🌿</span><h1>SustainWatch</h1><div class="tag">Manufacturing Monitor</div></div>
        <div class="nav-links">
          <a class="active"><span class="ic">📊</span>Dashboard</a>
          <a onclick="showPage('monitor',document.querySelectorAll('.tab')[2])"><span class="ic">📈</span>Data Monitor</a>
          <a onclick="showPage('recommendations',document.querySelectorAll('.tab')[3])"><span class="ic">💡</span>AI Suggestions</a>
          <a onclick="showPage('partners',document.querySelectorAll('.tab')[4])"><span class="ic">🤝</span>Partners</a>
        </div>
        <div class="nav-foot">
          <div class="nav-user"><div class="avatar">A</div><span>admin</span></div>
          <a onclick="showPage('login',document.querySelectorAll('.tab')[0])" style="font-size:.75rem;color:rgba(255,255,255,.5);cursor:pointer;">⏏ Logout</a>
        </div>
      </nav>
      <div class="main">
        <div class="page-hdr"><h2>📊 Sustainability Dashboard</h2><p>Live overview of your factory's resource consumption</p></div>
        <div class="alert alert-warn">⚠️ <div><strong>Energy threshold exceeded!</strong> Current: 510 kWh — Limit: 500 kWh (2% over)</div></div>
        <div class="metrics-grid">
          <div class="metric-card"><span class="icon">⚡</span><div class="lbl">Energy</div><div class="val">510<span class="unit">kWh</span></div><div class="sub">Limit: 500</div><div class="bar-bg"><div class="bar-fill br" style="width:100%"></div></div></div>
          <div class="metric-card"><span class="icon">💧</span><div class="lbl">Water</div><div class="val">1200<span class="unit">L</span></div><div class="sub">Limit: 1500</div><div class="bar-bg"><div class="bar-fill bb" style="width:80%"></div></div></div>
          <div class="metric-card"><span class="icon">📦</span><div class="lbl">Material</div><div class="val">350<span class="unit">kg</span></div><div class="sub">Limit: 500</div><div class="bar-bg"><div class="bar-fill ba" style="width:70%"></div></div></div>
          <div class="metric-card"><span class="icon">🗑️</span><div class="lbl">Waste</div><div class="val">45<span class="unit">kg</span></div><div class="sub">Limit: 60</div><div class="bar-bg"><div class="bar-fill bg" style="width:75%"></div></div></div>
          <div class="metric-card">
            <div class="lbl" style="margin-bottom:10px">🌱 Green Score</div>
            <div class="score-wrap">
              <div class="score-ring">
                <svg width="90" height="90" viewBox="0 0 90 90">
                  <circle cx="45" cy="45" r="36" fill="none" stroke="#e8efe8" stroke-width="8"/>
                  <circle cx="45" cy="45" r="36" fill="none" stroke="#1a7a3a" stroke-width="8" stroke-dasharray="176 226" stroke-linecap="round"/>
                </svg>
                <div class="sv">78</div>
              </div>
              <div class="score-info"><h3>Good</h3><p style="font-size:.72rem">Based on energy, water &amp; waste efficiency</p></div>
            </div>
            <div class="bar-bg"><div class="bar-fill bg" style="width:78%"></div></div>
          </div>
        </div>
        <div class="charts-grid">
          <div class="chart-wrap"><h4>⚡ Energy – last 7 days</h4><canvas id="cDashE"></canvas></div>
          <div class="chart-wrap"><h4>💧 Water – last 7 days</h4><canvas id="cDashW"></canvas></div>
          <div class="chart-wrap"><h4>📦 Material vs Waste</h4><canvas id="cDashMW"></canvas></div>
          <div class="chart-wrap"><h4>🌱 Green Score trend</h4><canvas id="cDashS"></canvas></div>
        </div>
      </div>
    </div>

    <!-- ════════════════ MONITOR ════════════════ -->
    <div class="page" id="page-monitor" style="flex-direction:row">
      <nav class="nav">
        <div class="nav-logo"><span class="ico">🌿</span><h1>SustainWatch</h1><div class="tag">Manufacturing Monitor</div></div>
        <div class="nav-links">
          <a onclick="showPage('dashboard',document.querySelectorAll('.tab')[1])"><span class="ic">📊</span>Dashboard</a>
          <a class="active"><span class="ic">📈</span>Data Monitor</a>
          <a onclick="showPage('recommendations',document.querySelectorAll('.tab')[3])"><span class="ic">💡</span>AI Suggestions</a>
          <a onclick="showPage('partners',document.querySelectorAll('.tab')[4])"><span class="ic">🤝</span>Partners</a>
        </div>
        <div class="nav-foot"><div class="nav-user"><div class="avatar">A</div><span>admin</span></div></div>
      </nav>
      <div class="main">
        <div class="page-hdr"><h2>📈 Data Monitor</h2><p>Log daily resource usage and track trends</p></div>
        <div class="card">
          <div class="card-title">➕ Add Today's Reading</div>
          <div class="form-grid">
            <div class="form-group"><label>Date</label><input type="date" value="2024-07-15"></div>
            <div class="form-group"><label>Energy (kWh)</label><input type="number" placeholder="e.g. 450"></div>
            <div class="form-group"><label>Water (L)</label><input type="number" placeholder="e.g. 1200"></div>
            <div class="form-group"><label>Material (kg)</label><input type="number" placeholder="e.g. 350"></div>
            <div class="form-group"><label>Waste (kg)</label><input type="number" placeholder="e.g. 45"></div>
            <div class="form-group"><label>Notes</label><input type="text" placeholder="Optional note"></div>
          </div>
          <button class="btn btn-primary">💾 Save Reading</button>
        </div>
        <div class="charts-grid" style="margin-bottom:20px">
          <div class="chart-wrap"><h4>⚡ Energy Usage</h4><canvas id="cMonE"></canvas></div>
          <div class="chart-wrap"><h4>💧 Water Usage</h4><canvas id="cMonW"></canvas></div>
        </div>
        <div class="card">
          <div class="card-title">📋 Recent Readings</div>
          <table class="data-table">
            <thead><tr><th>Date</th><th>Energy</th><th>Water</th><th>Material</th><th>Waste</th><th>Green Score</th><th>Notes</th><th></th></tr></thead>
            <tbody>
              <tr><td>2024-07-15</td><td class="exceed">510</td><td>1350</td><td>380</td><td>52</td><td style="color:#c47c00;font-family:var(--mono)">72.4%</td><td style="color:var(--text3)">—</td><td><button class="btn btn-danger">🗑</button></td></tr>
              <tr><td>2024-07-14</td><td>450</td><td>1200</td><td>350</td><td>45</td><td style="color:#1a7a3a;font-family:var(--mono)">78.0%</td><td style="color:var(--text3)">—</td><td><button class="btn btn-danger">🗑</button></td></tr>
              <tr><td>2024-07-13</td><td>420</td><td>1100</td><td>330</td><td>40</td><td style="color:#1a7a3a;font-family:var(--mono)">82.3%</td><td style="color:var(--text3)">Maintenance</td><td><button class="btn btn-danger">🗑</button></td></tr>
              <tr><td>2024-07-12</td><td>390</td><td>980</td><td>310</td><td>35</td><td style="color:#1a7a3a;font-family:var(--mono)">87.1%</td><td style="color:var(--text3)">—</td><td><button class="btn btn-danger">🗑</button></td></tr>
              <tr><td>2024-07-11</td><td>480</td><td>1300</td><td>370</td><td>50</td><td style="color:#c47c00;font-family:var(--mono)">74.5%</td><td style="color:var(--text3)">—</td><td><button class="btn btn-danger">🗑</button></td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- ════════════════ RECOMMENDATIONS ════════════════ -->
    <div class="page" id="page-recommendations" style="flex-direction:row">
      <nav class="nav">
        <div class="nav-logo"><span class="ico">🌿</span><h1>SustainWatch</h1><div class="tag">Manufacturing Monitor</div></div>
        <div class="nav-links">
          <a onclick="showPage('dashboard',document.querySelectorAll('.tab')[1])"><span class="ic">📊</span>Dashboard</a>
          <a onclick="showPage('monitor',document.querySelectorAll('.tab')[2])"><span class="ic">📈</span>Data Monitor</a>
          <a class="active"><span class="ic">💡</span>AI Suggestions</a>
          <a onclick="showPage('partners',document.querySelectorAll('.tab')[4])"><span class="ic">🤝</span>Partners</a>
        </div>
        <div class="nav-foot"><div class="nav-user"><div class="avatar">A</div><span>admin</span></div></div>
      </nav>
      <div class="main">
        <div class="page-hdr"><h2>💡 AI Sustainability Recommendations</h2><p>Data-driven strategies to reduce waste, energy, and resource consumption</p></div>
        <div class="metrics-grid">
          <div class="metric-card"><span class="icon">⚡</span><div class="lbl">Energy Tips</div><div class="val" style="font-size:1.4rem">5</div><div class="sub">Recommendations</div><div class="bar-bg"><div class="bar-fill bg" style="width:100%"></div></div></div>
          <div class="metric-card"><span class="icon">💧</span><div class="lbl">Water Tips</div><div class="val" style="font-size:1.4rem">5</div><div class="sub">Recommendations</div><div class="bar-bg"><div class="bar-fill bb" style="width:100%"></div></div></div>
          <div class="metric-card"><span class="icon">🗑️</span><div class="lbl">Waste Tips</div><div class="val" style="font-size:1.4rem">5</div><div class="sub">Recommendations</div><div class="bar-bg"><div class="bar-fill ba" style="width:100%"></div></div></div>
          <div class="metric-card"><span class="icon">📦</span><div class="lbl">Material Tips</div><div class="val" style="font-size:1.4rem">5</div><div class="sub">Recommendations</div><div class="bar-bg"><div class="bar-fill ba" style="width:100%"></div></div></div>
        </div>
        <div class="tips-cat">⚡ Energy Reduction Strategies</div>
        <div class="tip-list">
          <div class="tip-item"><span class="tip-num">E1</span>Switch machinery to sleep mode during non-production hours — saves up to 18% energy.</div>
          <div class="tip-item"><span class="tip-num">E2</span>Install LED high-bay lighting to cut lighting energy by 60%.</div>
          <div class="tip-item"><span class="tip-num">E3</span>Schedule heavy equipment to run during off-peak tariff hours.</div>
        </div>
        <div class="tips-cat">💧 Water Conservation Strategies</div>
        <div class="tip-list">
          <div class="tip-item"><span class="tip-num">W1</span>Implement a closed-loop cooling water recycling system.</div>
          <div class="tip-item"><span class="tip-num">W2</span>Install sub-meters on high-use lines to detect invisible leaks early.</div>
        </div>
        <div class="tips-cat">♻️ Waste Reduction &amp; Recycling</div>
        <div class="tip-list">
          <div class="tip-item"><span class="tip-num">R1</span>Conduct a waste audit to identify the top 3 waste streams — tackle them first.</div>
          <div class="tip-item"><span class="tip-num">R2</span>Partner with a certified e-waste recycler for electronics and batteries.</div>
        </div>
        <div class="formula-card">
          <div class="card-title">🌱 Green Score Formula</div>
          <div class="formula-code">GreenScore = ( EnergyEfficiency + WaterEfficiency + WasteReduction ) ÷ 3</div>
          <p>Each component scored 0–100 based on how far below the threshold the factory is.<br>
          <strong>Energy Efficiency</strong> = (1 − energy/500) × 100 &nbsp;|&nbsp; <strong>Water Efficiency</strong> = (1 − water/1500) × 100 &nbsp;|&nbsp; <strong>Waste Reduction</strong> = (1 − waste/60) × 100</p>
        </div>
      </div>
    </div>

    <!-- ════════════════ PARTNERS ════════════════ -->
    <div class="page" id="page-partners" style="flex-direction:row">
      <nav class="nav">
        <div class="nav-logo"><span class="ico">🌿</span><h1>SustainWatch</h1><div class="tag">Manufacturing Monitor</div></div>
        <div class="nav-links">
          <a onclick="showPage('dashboard',document.querySelectorAll('.tab')[1])"><span class="ic">📊</span>Dashboard</a>
          <a onclick="showPage('monitor',document.querySelectorAll('.tab')[2])"><span class="ic">📈</span>Data Monitor</a>
          <a onclick="showPage('recommendations',document.querySelectorAll('.tab')[3])"><span class="ic">💡</span>AI Suggestions</a>
          <a class="active"><span class="ic">🤝</span>Partners</a>
        </div>
        <div class="nav-foot"><div class="nav-user"><div class="avatar">A</div><span>admin</span></div></div>
      </nav>
      <div class="main">
        <div class="page-hdr"><h2>🤝 Supplier &amp; Recycling Partners</h2><p>Track your sustainability partners, recyclers, and material suppliers</p></div>
        <div class="metrics-grid" style="grid-template-columns:repeat(3,1fr);margin-bottom:20px">
          <div class="metric-card"><span class="icon">🤝</span><div class="lbl">Total Partners</div><div class="val" style="font-size:1.4rem">5</div><div class="bar-bg"><div class="bar-fill bg" style="width:100%"></div></div></div>
          <div class="metric-card"><span class="icon">✅</span><div class="lbl">Active</div><div class="val" style="font-size:1.4rem">4</div><div class="bar-bg"><div class="bar-fill bg" style="width:100%"></div></div></div>
          <div class="metric-card"><span class="icon">⏳</span><div class="lbl">Pending</div><div class="val" style="font-size:1.4rem">1</div><div class="bar-bg"><div class="bar-fill ba" style="width:60%"></div></div></div>
        </div>
        <div class="partner-grid">
          <div class="partner-card"><span class="pbadge p-rec">Recycler</span><div class="pname">EcoRecycle Ltd</div><div class="pmeta">♻️ Plastic / Metal<br>✉️ eco@recycle.com<br>📅 Since 2023-01-15</div><div style="margin-top:10px;display:flex;align-items:center;justify-content:space-between"><span class="pill pill-active">Active</span><button class="btn btn-danger">🗑 Remove</button></div></div>
          <div class="partner-card"><span class="pbadge p-sup">Supplier</span><div class="pname">GreenSupply Co.</div><div class="pmeta">♻️ Raw Materials<br>✉️ gs@green.com<br>📅 Since 2022-06-01</div><div style="margin-top:10px;display:flex;align-items:center;justify-content:space-between"><span class="pill pill-active">Active</span><button class="btn btn-danger">🗑 Remove</button></div></div>
          <div class="partner-card"><span class="pbadge p-rec">Recycler</span><div class="pname">WasteWise India</div><div class="pmeta">♻️ E-Waste<br>✉️ info@wastewise.in<br>📅 Since 2023-09-10</div><div style="margin-top:10px;display:flex;align-items:center;justify-content:space-between"><span class="pill pill-active">Active</span><button class="btn btn-danger">🗑 Remove</button></div></div>
          <div class="partner-card"><span class="pbadge p-par">Partner</span><div class="pname">AquaReuse Systems</div><div class="pmeta">♻️ Water Treatment<br>✉️ aq@aqua.com<br>📅 Since 2024-01-20</div><div style="margin-top:10px;display:flex;align-items:center;justify-content:space-between"><span class="pill pill-active">Active</span><button class="btn btn-danger">🗑 Remove</button></div></div>
          <div class="partner-card"><span class="pbadge p-pen">Supplier</span><div class="pname">BioGreen Solutions</div><div class="pmeta">♻️ Bio-materials<br>✉️ bio@green.com<br>📅 Since 2024-03-05</div><div style="margin-top:10px;display:flex;align-items:center;justify-content:space-between"><span class="pill pill-pending">Pending</span><button class="btn btn-danger">🗑 Remove</button></div></div>
        </div>
        <div class="card">
          <div class="card-title">➕ Add New Partner</div>
          <div class="form-grid">
            <div class="form-group"><label>Organisation Name</label><input type="text" placeholder="e.g. EcoRecycle Ltd"></div>
            <div class="form-group"><label>Type</label><select><option>Recycler</option><option>Supplier</option><option>Partner</option></select></div>
            <div class="form-group"><label>Material / Service</label><input type="text" placeholder="e.g. Plastic / Metal"></div>
            <div class="form-group"><label>Contact Email</label><input type="email" placeholder="contact@example.com"></div>
            <div class="form-group"><label>Status</label><select><option>Active</option><option>Pending</option></select></div>
            <div class="form-group"><label>Partner Since</label><input type="date" value="2024-07-15"></div>
          </div>
          <button class="btn btn-primary">🤝 Add Partner</button>
        </div>
      </div>
    </div>

  </div><!-- end app-frame -->
</div><!-- end shell -->

<script>
function showPage(id, tabEl) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.getElementById('page-' + id).classList.add('active');
  if (tabEl) tabEl.classList.add('active');
}

// ── Chart data ──
const labels = ['07-09','07-10','07-11','07-12','07-13','07-14','07-15'];
const energy   = [460,430,480,390,420,450,510];
const water    = [1250,1050,1300,980,1100,1200,1350];
const material = [360,340,370,310,330,350,380];
const waste    = [48,38,50,35,40,45,52];
const scores   = energy.map((e,i)=>{
  const ee=Math.max(0,Math.min(100,(1-e/500)*100));
  const we=Math.max(0,Math.min(100,(1-water[i]/1500)*100));
  const wr=Math.max(0,Math.min(100,(1-waste[i]/60)*100));
  return +((ee+we+wr)/3).toFixed(1);
});

Chart.defaults.font.family="'DM Mono',monospace";
Chart.defaults.font.size=10;
Chart.defaults.color='#7a9080';

function lineChart(id,data,color,limit){
  const ctx=document.getElementById(id);if(!ctx)return;
  new Chart(ctx,{type:'line',data:{labels,datasets:[
    {label:'Value',data,borderColor:color,backgroundColor:color+'18',borderWidth:2,pointRadius:3,fill:true,tension:.35},
    {label:'Limit',data:Array(7).fill(limit),borderColor:'#c0392b44',borderWidth:1.5,borderDash:[4,4],pointRadius:0}
  ]},options:{plugins:{legend:{display:false}},scales:{y:{beginAtZero:false}}}});
}
function barChart(id,d1,d2,c1,c2,l1,l2){
  const ctx=document.getElementById(id);if(!ctx)return;
  new Chart(ctx,{type:'bar',data:{labels,datasets:[
    {label:l1,data:d1,backgroundColor:c1+'88',borderColor:c1,borderWidth:1.5},
    {label:l2,data:d2,backgroundColor:c2+'88',borderColor:c2,borderWidth:1.5}
  ]},options:{plugins:{legend:{position:'bottom',labels:{font:{size:10}}}},scales:{y:{beginAtZero:true}}}});
}

// Dashboard charts
lineChart('cDashE',energy,'#1a7a3a',500);
lineChart('cDashW',water,'#1a5fa8',1500);
barChart('cDashMW',material,waste,'#2ea854','#c0392b','Material kg','Waste kg');
new Chart(document.getElementById('cDashS'),{type:'line',data:{labels,datasets:[{label:'Green Score',data:scores,borderColor:'#1a7a3a',backgroundColor:'#1a7a3a18',borderWidth:2.5,fill:true,tension:.4,pointRadius:4}]},options:{plugins:{legend:{display:false}},scales:{y:{min:0,max:100,ticks:{callback:v=>v+'%'}}}}});

// Monitor charts
lineChart('cMonE',energy,'#1a7a3a',500);
lineChart('cMonW',water,'#1a5fa8',1500);
</script>
</body>
</html>