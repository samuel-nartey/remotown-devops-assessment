#!/usr/bin/env python3
"""
monitor.py

A simple directory monitoring script for the DevOps Internship Assessment (Task 1).

What it does:
- Scans a given directory (one-time check, not a daemon)
- Compares the current contents against a saved "state" file from the last run
- Detects any NEW files that were not present during the previous scan
- Logs the filename, file size (in KB), and a timestamp for each new file
  to both the console and a log file (log.txt)

Usage:
    python3 monitor.py /path/to/directory

If no directory is given, it defaults to the current directory (".").

Assumptions:
- "New files" means files that exist now but were not recorded in the
  previous scan's state file (.monitor_state.json), stored in the same
  directory as this script.
- On the very first run, there is no previous state, so every file found
  is reported as "new" (this is treated as the baseline run).
- Only regular files are tracked (sub-directories are ignored, but you
  could extend this to walk subdirectories too).
- File size is reported in KB, rounded to 2 decimal places.
- Timestamp logged is the time the script detected the new file (the scan
  time), in ISO 8601 format.
"""

import os
import sys
import json
import datetime

STATE_FILE = ".monitor_state.json"
LOG_FILE = "log.txt"


def load_previous_state(state_path):
    """Load the set of filenames seen in the previous run, if any."""
    if os.path.exists(state_path):
        with open(state_path, "r") as f:
            return set(json.load(f))
    return set()


def save_current_state(state_path, filenames):
    """Save the current set of filenames so the next run can compare."""
    with open(state_path, "w") as f:
        json.dump(sorted(filenames), f, indent=2)


def get_current_files(directory):
    """Return a dict of {filename: full_path} for regular files only."""
    files = {}
    for entry in os.listdir(directory):
        full_path = os.path.join(directory, entry)
        if os.path.isfile(full_path):
            files[entry] = full_path
    return files


def format_size_kb(size_bytes):
    return round(size_bytes / 1024, 2)


def main():
    # Determine which directory to scan
    directory = sys.argv[1] if len(sys.argv) > 1 else "."

    if not os.path.isdir(directory):
        print(f"Error: '{directory}' is not a valid directory.")
        sys.exit(1)

    state_path = os.path.join(os.getcwd(), STATE_FILE)
    log_path = os.path.join(os.getcwd(), LOG_FILE)

    previous_files = load_previous_state(state_path)
    current_files = get_current_files(directory)
    current_filenames = set(current_files.keys())

    new_files = current_filenames - previous_files

    timestamp = datetime.datetime.now().isoformat(timespec="seconds")

    log_lines = []

    if not previous_files:
        log_lines.append(
            f"[{timestamp}] First run - baseline created with "
            f"{len(current_filenames)} existing file(s)."
        )

    if new_files:
        for name in sorted(new_files):
            full_path = current_files[name]
            size_kb = format_size_kb(os.path.getsize(full_path))
            line = f"[{timestamp}] NEW FILE: {name} | Size: {size_kb} KB"
            log_lines.append(line)
    else:
        if previous_files:
            log_lines.append(f"[{timestamp}] No new files detected.")

    # Print to console
    for line in log_lines:
        print(line)

    # Append to log file
    with open(log_path, "a") as f:
        for line in log_lines:
            f.write(line + "\n")

    # Save current state for next run
    save_current_state(state_path, current_filenames)


if __name__ == "__main__":
    main()
