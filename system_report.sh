#!/usr/bin/env bash
# Create a text report containing basic system information.
set -u

output_file="${1:-system_report.txt}"

{
  echo "SYSTEM REPORT"
  echo "============="
  echo "Date: $(date)"
  echo "User: $(whoami)"
  echo "Host: $(hostname)"
  echo "Kernel: $(uname -sr)"
  echo
  echo "Disk usage:"
  df -h
  echo
  echo "Memory:"
  if command -v free >/dev/null 2>&1; then
    free -h
  else
    echo "'free' command is not available on this system."
  fi
} > "$output_file"

echo "System report saved to: $output_file"
