# 🔍 Python Log Analyzer

A CLI tool that analyzes log files and generates detailed reports with error tracking, warning summaries, and statistics.

## 🚀 Features

- Parses common log formats (INFO, WARNING, ERROR, DEBUG, CRITICAL)
- Displays a formatted, color-coded report in the terminal
- Tracks top recurring errors with frequency count
- Saves reports as `.txt` files with timestamps
- Built with Click (CLI) and Rich (terminal formatting)

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)
![Click](https://img.shields.io/badge/CLI-Click-green)
![Rich](https://img.shields.io/badge/UI-Rich-purple)

## 📦 Installation

```bash
git clone https://github.com/mariolkotsiai/python-log-analyzer.git
cd python-log-analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## 💻 Usage

```bash
# Analyze a log file
python main.py logs/sample.log

# Save report to file
python main.py logs/sample.log --save

# Save to custom path
python main.py logs/sample.log --output reports/myreport.txt
```

## 📊 Sample Output

📂 Analyzing: logs/sample.log
┌─────────────────────────────────┐
│      📊 Log Analysis Report     │
├───────────────┬─────────────────┤
│ Total Entries │ 15              │
│ Errors        │ 4               │
│ Warnings      │ 3               │
│ Criticals     │ 1               │
└───────────────┴─────────────────┘
🔴 Top Errors:

(3x) Database connection failed: timeout after 30s
(1x) Failed to process request: null pointer exception


## 📁 Project Structure
python-log-analyzer/
├── src/
│   ├── parser.py      # Log file parser
│   ├── analyzer.py    # Analysis logic
│   └── reporter.py    # Report generation
├── logs/              # Input log files
├── reports/           # Generated reports
├── tests/             # Unit tests
├── main.py            # CLI entry point
└── requirements.txt

## 📄 License

MIT License