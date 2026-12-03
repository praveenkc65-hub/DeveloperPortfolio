#!/usr/bin/env bash
# Count regular files and directories in a supplied directory.
set -u

target="${1:-.}"

if [[ ! -d "$target" ]]; then
  echo "Error: '$target' is not a directory." >&2
  exit 1
fi

file_count=$(find "$target" -type f | wc -l)
directory_count=$(find "$target" -type d | wc -l)

echo "Directory summary for: $target"
echo "Regular files: $file_count"
echo "Directories (including the target): $directory_count"
