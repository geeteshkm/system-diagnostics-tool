# SysDiag — System Diagnostics Tool

A lightweight Python-based CLI tool that performs real-time system health diagnostics. Monitors CPU usage, RAM, Disk space, Network stats, and top running processes — with a clear health summary and warnings for critical thresholds.

---

## 🎯 Features

- **System Info**: OS, hostname, processor, report timestamp
- **CPU Monitoring**: Core count, frequency, per-core usage with visual bar
- **RAM Monitoring**: Total, used, available memory with usage bar and warnings
- **Disk Monitoring**: All drives with usage percentage and low-space alerts
- **Network Stats**: Bytes sent/received, packet counts, error detection, interface IPs
- **Top Processes**: Top 5 processes by CPU consumption
- **Health Summary**: Instant pass/fail report with actionable warnings

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.x |
| System Monitoring | psutil |
| OS Info | platform, socket |
| Date & Time | datetime |

---

## 📋 Prerequisites

- Python 3.7 or higher
- pip

---

## 🚀 Setup & Run

### Step 1: Clone the Repository
```
git clone https://github.com/geeteshkm/system-diagnostics-tool.git
cd system-diagnostics-tool
```

### Step 2: Install Dependencies
```
pip install -r requirements.txt
```

### Step 3: Run the Tool
```
python system_diagnostics.py
```

---

## 📸 Sample Output

```
  SysDiag - System Diagnostics Tool
  Built by Geetesh Muralitharan

==================================================
  SYSTEM INFORMATION
==================================================
  OS            : Windows 10
  Machine       : AMD64
  Processor     : Intel Core i5
  Hostname      : DESKTOP-GEETESH
  Report Time   : 2026-01-15 14:32:10

==================================================
  CPU USAGE
==================================================
  Physical Cores    : 4
  Logical Cores     : 8
  CPU Usage         : 23.0%
  Core 1  [████░░░░░░░░░░░░░░░░] 23%

==================================================
  HEALTH SUMMARY
==================================================
  ✓  System is healthy. No critical issues found.
==================================================
```

---

## 🚀 Future Enhancements

- [ ] Export diagnostic report to PDF/CSV
- [ ] Schedule automated health checks
- [ ] Email alerts when thresholds are breached
- [ ] GUI dashboard using Tkinter or Streamlit
- [ ] Docker container monitoring support

---

## 📜 License

MIT License — Free to use for educational and personal purposes.

---

## 👤 Author

**Geetesh Muralitharan**
- GitHub: [github.com/geeteshkm](https://github.com/geeteshkm)
- LinkedIn: [linkedin.com/in/geeteshkm](https://linkedin.com/in/geeteshkm)
- Email: geeteshkm25@gmail.com
