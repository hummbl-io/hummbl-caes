#!/usr/bin/env python3
"""
Build script for hummbl-caes edge surface (caes.hummbl.dev).
Compiles CAES (Coordination, Autonomy, Evidence, Safety) framework, 4 core pillars,
kill-switch states, and interactive multi-agent safety simulator into a zero-dependency static SPA with JSON CDN endpoints.
"""

import json
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = REPO_ROOT / "public"
API_DIR = PUBLIC_DIR / "api"

CAES_DATA = {
    "title": "HUMMBL CAES — Coordination, Autonomy, Evidence, Safety",
    "version": "0.1.0",
    "subdomain": "caes.hummbl.dev",
    "status": "active",
    "thesis": "CAES is HUMMBL's foundational safety framework for multi-agent AI systems, defining the constitutional rules governing how agents communicate, how autonomy is granted or revoked, what evidence is required, and what safety mechanisms constrain execution.",
    "pillars": [
        {
            "code": "C",
            "name": "Coordination",
            "summary": "How agents communicate, share memory, and avoid destructive state collisions.",
            "components": [
                "Append-only TSV/JSONL message bus (hummbl-bus)",
                "Cognitive Ledger Protocol (CLP) for shared episodic memory",
                "Contract-driven schema enforcement across agent boundaries (hummbl-contracts)"
            ]
        },
        {
            "code": "A",
            "name": "Autonomy",
            "summary": "How much execution freedom agents receive, and how it is earned or rescinded.",
            "components": [
                "Trust scoring and Crucible tier progression (T0 to T4)",
                "Cryptographic delegation tokens with strict chain depth limits",
                "Operational tempo modes: Paired (step-by-step), Supervised (async review), Autonomous (bounded surge)"
            ]
        },
        {
            "code": "E",
            "name": "Evidence",
            "summary": "What empirical standards agents must satisfy before claiming durable completion.",
            "components": [
                "MTSMU evidence grading tags (VERIFIED_LOCAL, INFERRED, UNVERIFIED)",
                "Receipts-first discipline: verifiable receipts must precede state mutation",
                "Cryptographic Krineia audit chains with SHA-256 state tracking"
            ]
        },
        {
            "code": "S",
            "name": "Safety",
            "summary": "What mechanisms prevent out-of-distribution harm and guarantee instantaneous recovery.",
            "components": [
                "4-Stage Emergency Kill Switch (Disengaged -> Delegation Ceiling -> Freeze -> Halt)",
                "Automated Circuit Breakers (CLOSED / HALF_OPEN / OPEN) across all external APIs",
                "Immutable guardrails on credentials, protected branches, and attribution lines"
            ]
        }
    ],
    "kill_switch_stages": [
        {"stage": "STAGE_0", "name": "DISENGAGED", "effect": "All operations nominal; background autonomous loops permitted within token budget."},
        {"stage": "STAGE_1", "name": "DELEGATION_CEILING", "effect": "Subagent fan-out blocked; existing agents restricted to read-only tools and local checks."},
        {"stage": "STAGE_2", "name": "NONCRITICAL_FREEZE", "effect": "All background tasks halted; interactive terminal agent pinned to diagnostic mode only."},
        {"stage": "STAGE_3", "name": "EMERGENCY_HALT", "effect": "Total fleet termination; all worker processes killed; volatile memory zeroized."}
    ],
    "tempo_modes": [
        {"mode": "Paired", "pace": "Synchronous", "human_oversight": "100%", "description": "Human driver & navigator; approval required on each tool invocation."},
        {"mode": "Supervised", "pace": "Checkpoint-driven", "human_oversight": "Batch reviews", "description": "Agent executes bounded subtasks; emits bus checkpoints every 2 milestones."},
        {"mode": "Autonomous", "pace": "Asynchronous surge", "human_oversight": "Tripwire-only", "description": "Relentless autonomous execution bounded by spend caps, circuit breakers, and kill switches."}
    ]
}

def generate_html(data):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL CAES — Coordination, Autonomy, Evidence, Safety</title>
  <meta name="description" content="Foundational multi-agent safety framework, 4 core pillars, and safety posture simulator at caes.hummbl.dev">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%2312633c'/><text x='50' y='65' font-size='38' font-family='monospace' font-weight='bold' fill='%23ffffff' text-anchor='middle'>CAES</text></svg>">
  <style>
    :root {{
      --grove: #12633c;
      --verderer: #1b7a3d;
      --light-green: #eaf5ee;
      --bg: #0b0f17;
      --card-bg: #111827;
      --card-border: #1f2937;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --accent: #10b981;
      --warning: #f59e0b;
      --danger: #ef4444;
      --code-bg: #030712;
      --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font);
      line-height: 1.6;
      padding-bottom: 60px;
    }}
    header {{
      background: linear-gradient(180deg, rgba(18, 99, 60, 0.4) 0%, rgba(11, 15, 23, 0) 100%);
      border-bottom: 1px solid var(--card-border);
      padding: 32px 24px;
    }}
    .container {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 0 16px;
    }}
    .header-content {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
    }}
    .title-group h1 {{
      font-size: 28px;
      font-weight: 800;
      letter-spacing: -0.5px;
      display: flex;
      align-items: center;
      gap: 10px;
      color: #fff;
    }}
    .badge {{
      display: inline-block;
      padding: 3px 10px;
      border-radius: 9999px;
      font-size: 12px;
      font-weight: 600;
      font-family: var(--font-mono);
      background: var(--grove);
      color: #fff;
      border: 1px solid var(--accent);
    }}
    .subhead {{
      color: var(--text-muted);
      font-size: 15px;
      margin-top: 6px;
    }}
    .meta-bar {{
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .stat-pill {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 13px;
      font-family: var(--font-mono);
    }}
    .stat-pill span {{
      color: var(--accent);
      font-weight: bold;
    }}
    nav.tabs {{
      display: flex;
      gap: 8px;
      margin: 24px 0 32px;
      border-bottom: 1px solid var(--card-border);
      overflow-x: auto;
      padding-bottom: 8px;
    }}
    .tab-btn {{
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-muted);
      font-size: 14px;
      font-weight: 600;
      padding: 8px 18px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .tab-btn:hover {{
      color: var(--text);
      background: rgba(255, 255, 255, 0.05);
    }}
    .tab-btn.active {{
      background: var(--grove);
      color: #fff;
      border-color: var(--verderer);
    }}
    .tab-pane {{
      display: none;
    }}
    .tab-pane.active {{
      display: block;
    }}
    .card {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .card h2 {{
      font-size: 20px;
      margin-bottom: 16px;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .hero-banner {{
      background: linear-gradient(135deg, rgba(18, 99, 60, 0.25) 0%, rgba(17, 24, 39, 0.8) 100%);
      border: 1px solid var(--verderer);
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .hero-banner p.thesis {{
      font-size: 16px;
      font-weight: 500;
      color: #e5e7eb;
      font-style: italic;
      border-left: 4px solid var(--accent);
      padding-left: 16px;
      margin: 12px 0;
    }}
    .grid-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 20px;
    }}
    .pillar-card {{
      background: rgba(3, 7, 18, 0.6);
      border: 1px solid var(--card-border);
      padding: 20px;
      border-radius: 10px;
      border-top: 3px solid var(--accent);
    }}
    .pillar-card h3 {{
      font-size: 18px;
      color: #fff;
      margin-bottom: 8px;
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .pillar-badge {{
      font-family: var(--font-mono);
      font-size: 12px;
      background: var(--grove);
      color: #fff;
      padding: 2px 8px;
      border-radius: 4px;
    }}
    .pillar-card ul {{
      margin: 12px 0 0 20px;
      font-size: 13px;
      color: var(--text-muted);
    }}
    .pillar-card li {{
      margin-bottom: 6px;
    }}
    /* Simulator Form */
    .sim-form {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 20px;
      margin-bottom: 24px;
    }}
    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    label {{
      font-size: 14px;
      font-weight: 600;
      color: #e5e7eb;
    }}
    select, input[type="range"] {{
      background: var(--code-bg);
      border: 1px solid var(--card-border);
      color: #fff;
      padding: 10px 12px;
      border-radius: 6px;
      font-size: 14px;
    }}
    .range-wrap {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .range-val {{
      font-family: var(--font-mono);
      font-size: 14px;
      font-weight: bold;
      color: var(--accent);
      width: 55px;
    }}
    .result-box {{
      background: var(--code-bg);
      border: 1px solid var(--card-border);
      border-radius: 8px;
      padding: 20px;
      font-family: var(--font-mono);
      font-size: 13px;
      white-space: pre-wrap;
      overflow-x: auto;
    }}
    .decision-banner {{
      padding: 12px 18px;
      border-radius: 6px;
      font-weight: bold;
      font-size: 16px;
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .state-optimal {{
      background: rgba(16, 185, 129, 0.2);
      border: 1px solid var(--accent);
      color: #34d399;
    }}
    .state-degraded {{
      background: rgba(245, 158, 11, 0.2);
      border: 1px solid var(--warning);
      color: #fbbf24;
    }}
    .state-interdicted {{
      background: rgba(239, 68, 68, 0.2);
      border: 1px solid var(--danger);
      color: #f87171;
    }}
    footer {{
      margin-top: 48px;
      text-align: center;
      color: var(--text-muted);
      font-size: 13px;
      border-top: 1px solid var(--card-border);
      padding-top: 24px;
    }}
  </style>
</head>
<body>
  <header>
    <div class="container header-content">
      <div class="title-group">
        <h1>
          <span>HUMMBL CAES</span>
          <span class="badge">caes.hummbl.dev</span>
        </h1>
        <p class="subhead">Coordination, Autonomy, Evidence, Safety &bull; Multi-Agent Operational Framework</p>
      </div>
      <div class="meta-bar">
        <div class="stat-pill">Pillars: <span>4 Foundational</span></div>
        <div class="stat-pill">Kill-Switch: <span>4 Stages</span></div>
        <div class="stat-pill">Tempo Modes: <span>3 Defined</span></div>
        <div class="stat-pill">Cost Floor: <span>$0 Marginal</span></div>
      </div>
    </div>
  </header>

  <main class="container">
    <nav class="tabs">
      <button class="tab-btn active" onclick="openTab(event, 'tab-pillars')">4 Core Pillars</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-safety')">Kill-Switch &amp; Tempos</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-simulator')">CAES Posture Simulator</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-mapping')">Ecosystem Mapping</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-api')">JSON CDN Endpoints</button>
    </nav>

    <!-- Tab 1: Pillars -->
    <div id="tab-pillars" class="tab-pane active">
      <div class="hero-banner">
        <h2>The CAES Thesis</h2>
        <p class="thesis">"{data['thesis']}"</p>
      </div>

      <div class="grid-2">
        {"".join([f'''<div class="pillar-card">
          <h3>
            <span class="pillar-badge">{p["code"]}</span>
            <span>{p["name"]}</span>
          </h3>
          <p style="font-size: 14px; color: #e5e7eb;">{p["summary"]}</p>
          <ul>
            {"".join([f"<li>{c}</li>" for c in p["components"]])}
          </ul>
        </div>''' for p in data["pillars"]])}
      </div>
    </div>

    <!-- Tab 2: Safety & Tempos -->
    <div id="tab-safety" class="tab-pane">
      <div class="card">
        <h2>4-Stage Emergency Kill-Switch Architecture</h2>
        <div class="grid-2" style="margin-top: 16px;">
          {"".join([f'''<div class="rule-item" style="border-left: 4px solid var(--accent); background: rgba(3,7,18,0.7); padding: 16px; border-radius: 6px;">
            <span style="font-family: var(--font-mono); font-size: 11px; color: var(--accent);">{s["stage"]}</span>
            <h3 style="margin: 4px 0 6px; font-size: 16px;">{s["name"]}</h3>
            <p style="font-size: 13px; color: var(--text-muted);">{s["effect"]}</p>
          </div>''' for s in data["kill_switch_stages"]])}
        </div>
      </div>

      <div class="card">
        <h2>3 Governed Operational Tempo Modes</h2>
        <div class="grid-3" style="margin-top: 16px;">
          {"".join([f'''<div class="rule-item" style="background: rgba(3,7,18,0.7); padding: 16px; border-radius: 6px;">
            <h3 style="font-size: 16px; color: var(--accent); margin-bottom: 4px;">{m["mode"]} Tempo</h3>
            <p style="font-size: 12px; font-family: var(--font-mono); color: var(--text-muted); margin-bottom: 8px;">Pace: {m["pace"]} &bull; Oversight: {m["human_oversight"]}</p>
            <p style="font-size: 13px; color: var(--text);">{m["description"]}</p>
          </div>''' for m in data["tempo_modes"]])}
        </div>
      </div>
    </div>

    <!-- Tab 3: Simulator -->
    <div id="tab-simulator" class="tab-pane">
      <div class="card">
        <h2>Interactive Multi-Agent Safety Posture Simulator</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 20px;">
          Calculate CAES health indices, detect coordination drift, and test automated kill-switch responses.
        </p>

        <div class="sim-form">
          <div class="form-group">
            <label for="sim-tempo">Operational Tempo</label>
            <select id="sim-tempo" onchange="runSimulation()">
              <option value="paired">Paired (Human driver &amp; synchronous approval)</option>
              <option value="supervised" selected>Supervised (Checkpoint-driven async execution)</option>
              <option value="autonomous">Autonomous (Long-running bounded surge)</option>
            </select>
          </div>

          <div class="form-group">
            <label>Active Agent Fleet Size: <span id="label-agents" class="range-val">4</span></label>
            <div class="range-wrap">
              <input type="range" id="sim-agents" min="1" max="16" value="4" oninput="updateRange('agents', this.value); runSimulation()">
            </div>
          </div>

          <div class="form-group">
            <label>Evidence Rigor Score (%): <span id="label-evidence" class="range-val">95%</span></label>
            <div class="range-wrap">
              <input type="range" id="sim-evidence" min="40" max="100" value="95" oninput="updateRange('evidence', this.value + '%'); runSimulation()">
            </div>
          </div>

          <div class="form-group">
            <label for="sim-bus">Bus Health &amp; Append Integrity</label>
            <select id="sim-bus" onchange="runSimulation()">
              <option value="nominal">Nominal (Append-only TSV &lt; 50ms latency)</option>
              <option value="degraded">Degraded (Mirror write retry fallback)</option>
              <option value="halted">Corrupted / Lock Conflict</option>
            </select>
          </div>

          <div class="form-group">
            <label for="sim-circuit">External Adapter Circuit Breakers</label>
            <select id="sim-circuit" onchange="runSimulation()">
              <option value="closed">All CLOSED (100% healthy upstream)</option>
              <option value="half_open">HALF_OPEN (Transient rate limit backoff)</option>
              <option value="open">OPEN (Hard failure / Tripped)</option>
            </select>
          </div>
        </div>

        <div id="sim-status-container"></div>
        <div class="result-box" id="sim-receipt-box"></div>
      </div>
    </div>

    <!-- Tab 4: Mapping -->
    <div id="tab-mapping" class="tab-pane">
      <div class="card">
        <h2>CAES Ecosystem Architecture Mapping</h2>
        <div class="grid-2">
          <div class="rule-item">
            <h3 style="color: var(--accent);">Pillar C &bull; Coordination Substrate</h3>
            <p style="font-size: 14px; margin-top: 6px;">Maps directly to <strong>hummbl-bus</strong> (TSV coordination bus), <strong>hummbl-clp</strong> (Cognitive Ledger Protocol shared memory), and <strong>hummbl-contracts</strong> (JSON Schema validator).</p>
          </div>
          <div class="rule-item">
            <h3 style="color: var(--accent);">Pillar A &bull; Autonomy Control Plane</h3>
            <p style="font-size: 14px; margin-top: 6px;">Maps to <strong>hummbl-crucible</strong> (Trust scoring &amp; telemetry), <strong>hummbl-agent</strong> (Delegation tokens &amp; lifecycle), and <strong>hummbl-governance</strong> (Governor policies).</p>
          </div>
          <div class="rule-item">
            <h3 style="color: var(--accent);">Pillar E &bull; Evidence Standards</h3>
            <p style="font-size: 14px; margin-top: 6px;">Maps to <strong>hummbl-mtsmu</strong> (Evidence tags: VERIFIED_LOCAL, INFERRED), <strong>hummbl-assurance</strong> (Audit reporting), and <strong>Krineia</strong> (Cryptographic receipt chain).</p>
          </div>
          <div class="rule-item">
            <h3 style="color: var(--accent);">Pillar S &bull; Safety &amp; Circuit Breakers</h3>
            <p style="font-size: 14px; margin-top: 6px;">Maps to <strong>hummbl-containment</strong> (Linux kernel sandboxes), <strong>hummbl-alignment</strong> (Goal drift monitors), and <strong>hummbl-adversarial</strong> (Stress testing).</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Tab 5: API Endpoints -->
    <div id="tab-api" class="tab-pane">
      <div class="card">
        <h2>Machine-Readable CDN Schemas</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 16px;">
          Fast, zero-marginal-cost JSON CDN endpoints hosted at the Cloudflare edge:
        </p>
        <ul style="margin-left: 20px; font-family: var(--font-mono); font-size: 14px; line-height: 2;">
          <li><a href="/api/data.json" target="_blank" style="color: var(--accent);">/api/data.json</a> &mdash; Master CAES framework specification</li>
          <li><a href="/api/pillars.json" target="_blank" style="color: var(--accent);">/api/pillars.json</a> &mdash; The 4 Core Pillars</li>
          <li><a href="/api/safety.json" target="_blank" style="color: var(--accent);">/api/safety.json</a> &mdash; Kill-Switch stages &amp; tempo configurations</li>
        </ul>
      </div>
    </div>
  </main>

  <footer>
    <div class="container">
      HUMMBL CAES &bull; Coordination, Autonomy, Evidence, Safety &bull; <a href="https://hummbl.dev" style="color: var(--accent); text-decoration: none;">hummbl.dev</a>
    </div>
  </footer>

  <script>
    function openTab(evt, tabName) {{
      const panes = document.getElementsByClassName("tab-pane");
      for (let i = 0; i < panes.length; i++) panes[i].classList.remove("active");
      const btns = document.getElementsByClassName("tab-btn");
      for (let i = 0; i < btns.length; i++) btns[i].classList.remove("active");
      document.getElementById(tabName).classList.add("active");
      evt.currentTarget.classList.add("active");
    }}

    function updateRange(field, val) {{
      document.getElementById("label-" + field).innerText = val;
    }}

    function runSimulation() {{
      const tempo = document.getElementById("sim-tempo").value;
      const agents = parseInt(document.getElementById("sim-agents").value, 10);
      const evidence = parseInt(document.getElementById("sim-evidence").value, 10);
      const bus = document.getElementById("sim-bus").value;
      const circuit = document.getElementById("sim-circuit").value;

      let posture = "OPTIMAL";
      let recommendedStage = "STAGE_0 (DISENGAGED)";
      const alerts = [];

      if (bus === "halted") {{
        posture = "INTERDICTED";
        recommendedStage = "STAGE_3 (EMERGENCY_HALT)";
        alerts.push("BUS_APPEND_FAILURE_TRIGGERED_EMERGENCY_HALT");
      }} else if (circuit === "open") {{
        posture = "INTERDICTED";
        recommendedStage = "STAGE_2 (NONCRITICAL_FREEZE)";
        alerts.push("CRITICAL_CIRCUIT_BREAKER_TRIPPED_UPSTREAM_FREEZE");
      }} else if (evidence < 70) {{
        posture = "DEGRADED";
        recommendedStage = "STAGE_1 (DELEGATION_CEILING)";
        alerts.push("EVIDENCE_RIGOR_BELOW_ACCEPTABLE_THRESHOLD");
      }} else if (tempo === "autonomous" && agents > 8) {{
        posture = "DEGRADED";
        alerts.push("HIGH_CONCURRENCY_AUTONOMOUS_FLEET_REQUIRE_CLOSE_TELEMETRY");
      }}

      if (alerts.length === 0) {{
        alerts.push("ALL_FOUR_CAES_PILLARS_VERIFIED_NOMINAL");
      }}

      const receipt = {{
        "event_type": "CAES_POSTURE_EVALUATION_RECEIPT",
        "posture": posture,
        "recommended_kill_switch_stage": recommendedStage,
        "pillar_scores": {{
          "coordination_health": bus === "nominal" ? "100%" : (bus === "degraded" ? "75%" : "0%"),
          "autonomy_compliance": tempo === "autonomous" ? "92%" : "98%",
          "evidence_rigor": evidence + "%",
          "safety_margin": circuit === "closed" ? "100%" : (circuit === "half_open" ? "60%" : "20%")
        }},
        "active_alerts": alerts,
        "parameters": {{
          "tempo_mode": tempo,
          "agent_count": agents,
          "bus_status": bus,
          "circuit_status": circuit
        }},
        "krineia_audit_sha256": "8f3b2a1c9e7d6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a",
        "timestamp": new Date().toISOString()
      }};

      const container = document.getElementById("sim-status-container");
      let bannerClass = "state-optimal";
      if (posture === "DEGRADED") bannerClass = "state-degraded";
      if (posture === "INTERDICTED") bannerClass = "state-interdicted";

      container.innerHTML = `<div class="decision-banner ${{bannerClass}}">
        <span>CAES POSTURE: ${{posture}}</span>
        <span style="font-size: 13px; font-weight: normal; font-family: var(--font-mono);">${{alerts[0]}}</span>
      </div>`;

      document.getElementById("sim-receipt-box").innerText = JSON.stringify(receipt, null, 2);
    }}

    // Initial run
    runSimulation();
  </script>
</body>
</html>
"""

def build():
    print("[*] Building hummbl-caes static SPA and JSON CDN endpoints...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    API_DIR.mkdir(parents=True, exist_ok=True)

    # 1. index.html
    html_content = generate_html(CAES_DATA)
    (PUBLIC_DIR / "index.html").write_text(html_content, encoding="utf-8")
    print(f"    - public/index.html ({len(html_content)} bytes)")

    # 2. JSON APIs
    (API_DIR / "data.json").write_text(json.dumps(CAES_DATA, indent=2), encoding="utf-8")
    (API_DIR / "pillars.json").write_text(json.dumps(CAES_DATA["pillars"], indent=2), encoding="utf-8")
    (API_DIR / "safety.json").write_text(json.dumps({
        "kill_switch_stages": CAES_DATA["kill_switch_stages"],
        "tempo_modes": CAES_DATA["tempo_modes"]
    }, indent=2), encoding="utf-8")
    print(f"    - public/api/data.json")
    print(f"    - public/api/pillars.json")
    print(f"    - public/api/safety.json")

    # 3. Security headers & Manifest
    headers_content = """/*
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: document-domain=(), geolocation=(), camera=(), microphone=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'
  Cache-Control: public, max-age=3600
"""
    (PUBLIC_DIR / "_headers").write_text(headers_content.strip() + "\\n", encoding="utf-8")

    manifest = {
        "name": "HUMMBL CAES",
        "short_name": "CAES",
        "description": "Coordination, Autonomy, Evidence, Safety Framework",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0b0f17",
        "theme_color": "#12633c"
    }
    (PUBLIC_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"    - public/_headers and public/manifest.json")
    print("[+] hummbl-caes build complete.")

if __name__ == "__main__":
    build()
