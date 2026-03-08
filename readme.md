# Log Monitor

A lightweight **real-time log monitoring CLI** that detects patterns in log files and generates alerts and metrics.

This project is a simplified observability tool inspired by systems like Splunk, Datadog log alerts, and `tail -f` based monitoring tools.

It is designed as a **learning project for Python systems programming**, focusing on file streaming, pattern detection, and CLI application design.

---

# Badges

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-learning--project-orange)

---

# Overview

Modern systems rely heavily on logs for diagnosing issues and monitoring application health.
This tool monitors log files in real time and alerts when predefined patterns appear.

Typical use cases include:

- Detecting application errors
- Monitoring infrastructure logs
- Tracking warnings and timeouts
- Building metrics from log activity

Example monitored log file:

```
/var/log/app.log
```

Example log entries:

```
INFO Server started
WARNING disk usage high
ERROR connection refused
```

When a pattern is detected, the system emits an alert:

```
[2026-03-07 14:10:32] ALERT
file: app.log
pattern: ERROR
severity: high
message: ERROR connection refused to database
```

---

# Features

- Real-time log monitoring
- Regex-based pattern detection
- Alert generation
- Runtime metrics tracking
- YAML configuration
- CLI interface
- Modular architecture

---

# Architecture

```
        ┌───────────────┐
        │     CLI       │
        │  (main.py)    │
        └───────┬───────┘
                │
        ┌───────▼────────┐
        │   Config Loader │
        │   (config.py)   │
        └───────┬─────────┘
                │
        ┌───────▼────────┐
        │   Log Watcher  │
        │   (watcher.py) │
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │ Pattern Matcher │
        │  (matcher.py)   │
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │ Alert Manager  │
        │  (alerts.py)   │
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │ Metrics Store  │
        │ (metrics.py)   │
        └────────────────┘
```

---

# Project Structure

```
log-monitor/
│
├── log_monitor/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── watcher.py
│   ├── matcher.py
│   ├── alerts.py
│   └── metrics.py
│
├── configs/
│   └── config.yaml
│
├── logs/
│   └── alerts.log
│
├── scripts/
│   └── sample_log_generator.py
│
├── tests/
│   ├── test_matcher.py
│   └── test_watcher.py
│
├── requirements.txt
├── main.py
└── README.md
```

---

# Installation

### 1. Clone the repository

```
git clone https://github.com/yourname/log-monitor.git
cd log-monitor
```

---

### 2. Create a virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

Example `requirements.txt`:

```
watchdog
pyyaml
```

---

# Configuration

The tool uses a YAML configuration file.

Example:

```
configs/config.yaml
```

Example configuration:

```yaml
logs:
  - /var/log/app.log
  - /var/log/nginx/error.log

patterns:
  - name: error
    regex: "ERROR"
    severity: high

  - name: warning
    regex: "WARNING"
    severity: medium

  - name: timeout
    regex: "timeout"
    severity: medium
```

---

# Usage

### Start monitoring logs

```
python main.py run
```

Using a custom config:

```
python main.py run --config configs/config.yaml
```

---

### Show metrics

```
python main.py metrics
```

Example output:

```
ERROR: 5
WARNING: 12
timeout: 2
```

---

### Test a pattern manually

```
python main.py test-pattern "ERROR database connection failed"
```

---

# Example Runtime Flow

```
CLI starts
   ↓
Configuration loads
   ↓
Log watcher attaches to files
   ↓
New lines detected
   ↓
Lines sent to matcher
   ↓
Pattern match found
   ↓
Alert emitted
   ↓
Metrics updated
```

---

# Development

### Run tests

```
pytest
```

---

### Generate fake logs

To simulate log traffic:

```
python scripts/sample_log_generator.py
```

This script writes random log messages so the monitor can detect patterns.

---

# Development Roadmap

### Milestone 1 — Basic CLI

- CLI entry point
- Config loading
- Command parsing

---

### Milestone 2 — Pattern Engine

- Regex matching
- Pattern objects
- Match events

---

### Milestone 3 — Log Streaming

- Implement `tail -f` behavior
- Detect appended lines
- Process logs continuously

---

### Milestone 4 — Alert System

- Structured alert output
- Alert logging
- Severity tagging

---

### Milestone 5 — Metrics

- Pattern counters
- Summary output
- Runtime stats

---

### Milestone 6 — Advanced Features

Optional improvements:

- multi-file concurrency
- alert rate limiting
- Slack notifications
- persistent metrics (SQLite)
- web dashboard
- Prometheus metrics endpoint

---

# Future Enhancements

- Log rotation support
- JSON log parsing
- alert aggregation
- time-window alerting (e.g., 10 errors in 60s)
- distributed log monitoring

---

# Why This Project Exists

This repository is primarily a **learning project for building production-style CLI tools in Python**.

Concepts explored:

- streaming file IO
- regex processing
- configuration-driven systems
- observability tooling
- modular architecture

---

# License

MIT License
