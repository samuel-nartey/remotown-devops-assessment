# Task 1 — Directory Monitor Script

## What it does

`monitor.py` scans a target directory once and reports any files that are
**new since the last scan**. For each new file it logs:

- Filename
- File size (in KB)
- Timestamp of detection

Output is printed to the console **and** appended to `log.txt`.

## How it works

On each run, the script:

1. Loads the list of files it saw last time (stored in `.monitor_state.json`).
2. Lists the files currently in the target directory.
3. Compares the two lists — anything in "current" but not in "previous" is
   reported as a new file.
4. Saves the current list as the new baseline for the next run.

On the **first run**, there is no previous state, so the script creates a
baseline (it reports how many files it found, but doesn't flag them all as
"new" individually — see Assumptions below).

## How to run it

```bash
python3 monitor.py /path/to/directory

or on windows

python monitor.py path


```
NB;In one of the test I used "." indicating the current directory

If no path is given, it defaults to the current directory (`.`):

```bash
python3 monitor.py
```

## Example

```bash
$ python3 monitor.py ./watched_folder
[2026-05-10T09:15:02] First run - baseline created with 2 existing file(s).

$ touch ./watched_folder/report.csv
$ python3 monitor.py ./watched_folder
[2026-05-10T09:16:40] NEW FILE: report.csv | Size: 0.0 KB
```

## Assumptions

- "New" means a file that wasn't present during the previous run, tracked
  via a small JSON state file (`.monitor_state.json`).
- Only files directly inside the given directory are checked
  (sub-folders are not recursed into).
- File size is shown in KB, rounded to 2 decimal places.
- The script is a one-shot check, not a background daemon — it's meant to
  be run manually or on a schedule (e.g. via cron or a CI job).
- The first run establishes a baseline rather than reporting every existing
  file as "new", since on a fresh setup that wouldn't be meaningful.

## What I'd add with more time

- Recursive scanning of subdirectories
- Detecting deleted/modified files, not just new ones
- A `--watch` mode using a library like `watchdog` for real-time monitoring
- Unit tests for the comparison logic
