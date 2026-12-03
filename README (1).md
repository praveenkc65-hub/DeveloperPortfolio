# Q2 — Bash Automation Scripts

## 1. system_report.sh
Collects date, username, hostname, kernel, disk usage and memory information into a text report.

Run:
```bash
chmod +x system_report.sh
./system_report.sh
```
Optional output filename:
```bash
./system_report.sh my_report.txt
```

## 2. file_summary.sh
Counts regular files and directories in a specified directory.

Run:
```bash
chmod +x file_summary.sh
./file_summary.sh .
```

## Expected result
The first script prints the path where the report was saved. The second prints file and directory counts. Exact counts depend on the directory being checked.

**Evidence:** Add a screenshot of your own successful runs to `../Screenshots/shell-script-run.png`.
