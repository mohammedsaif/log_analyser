# Python Log File Analyzer & Automated Classifier

A lightweight, high-performance Python application designed to generate, parse, analyze, and categorize application log files. It demonstrates standard Python file I/O operations alongside data frequency analysis using Pandas.

---

## 📌 Problem Statement

In modern software applications, monitoring system health and diagnosing operational failures requires analyzing large-scale log data. Raw, unstructured log streams make it difficult to quickly isolate critical system failures (`ERROR`) or performance bottlenecks (`WARNING`). 

This project solves this challenge by:
1. Synthesizing standard multi-level log records (`INFO`, `WARNING`, `ERROR`).
2. Parsing and categorizing logs into segregated storage files (`errors.txt`, `warnings.txt`).
3. Performing quantitative frequency and percentage distribution analysis using **Pandas**.

---

## 🛠️ Project Architecture & Workflow

```
┌──────────────────────────┐
│  Generate Log Stream     │ ---> application.log (30+ entries)
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│  File I/O Parsing Engine │ ---> Reads line-by-line & counts levels
└────────────┬─────────────┘
             │
             ├───> errors.txt (Isolated ERROR logs)
             └───> warnings.txt (Isolated WARNING logs)
             │
             ▼
┌──────────────────────────┐
│  Pandas Data Engine      │ ---> Frequency & Percentage Distribution Analysis
└──────────────────────────┘
```

---

## 📁 Repository Structure

```
.
├── log_analyzer.py      # Main Python script for generation, parsing, and analysis
├── application.log      # Output: Full generated log stream (30+ lines)
├── errors.txt           # Output: Isolated ERROR log lines
├── warnings.txt         # Output: Isolated WARNING log lines
├── README.md            # Project documentation
└── requirements.txt     # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.8+ installed on your system.

### 1. Install Dependencies

Install required libraries (such as `pandas`):

```bash
pip install -r requirements.txt
```

*(Or simply run `pip install pandas`)*

### 2. Run the Script

Execute the main Python script:

```bash
python log_analyzer.py
```

---

## 📊 Sample Output & Frequency Analysis

Upon execution, the script generates output metrics directly in the console:

```
=== LOG ANALYSIS METRICS ===
Total log entries:   31
INFO occurrences:    19
WARNING occurrences: 6
ERROR occurrences:   6

Saved filtered entries to 'errors.txt' and 'warnings.txt'.

=== PANDAS FREQUENCY ANALYSIS ===
Log Level Frequency:
INFO       19
WARNING     6
ERROR       6

Log Level Percentage Distribution:
INFO       61.29%
WARNING    19.35%
ERROR      19.35%
```

---

## 📝 Code Breakdown (`log_analyzer.py`)

```python
import pandas as pd

# 1. Generate Log Stream
log_entries = [
    "INFO - Application started",
    "WARNING - High memory usage detected: 78%",
    "ERROR - Database connection failed: timeout after 5000ms",
    # ... 30+ comprehensive log entries ...
]

with open("application.log", "w") as f:
    for entry in log_entries:
        f.write(entry + "
")

# 2. Parse & Classify Logs
total_count = info_count = warning_count = error_count = 0
errors, warnings = [], []

with open("application.log", "r") as f:
    for line in f:
        total_count += 1
        line_clean = line.strip()
        if line_clean.startswith("INFO"):
            info_count += 1
        elif line_clean.startswith("WARNING"):
            warning_count += 1
            warnings.append(line_clean)
        elif line_clean.startswith("ERROR"):
            error_count += 1
            errors.append(line_clean)

# 3. Export Isolated Logs
with open("errors.txt", "w") as f:
    f.write("\n".join(errors) + "\n")

with open("warnings.txt", "w") as f:
    f.write("\n".join(warnings) + "\n")

# 4. Bonus: Pandas Data Analysis
df = pd.read_csv("application.log", sep=" - ", engine="python", names=["LogLevel", "Message"])
print(df["LogLevel"].value_counts())
print((df["LogLevel"].value_counts(normalize=True) * 100).map("{:.2f}%".format))
```
