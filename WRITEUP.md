# Write-up — DevOps Engineer Internship Assessment

**Candidate:** Samuel Nartey
**Repository:** [link to your GitHub repo — add after pushing]

## 1. What part of the assessment did you find most challenging, and how did you approach it?

The most challenging part was Task 1 — deciding what "new file" should
actually mean for a one-shot (non-daemon) script. Since the script doesn't
run continuously, it has nothing to compare against unless it remembers
what it saw last time. I approached this by having the script save a small
JSON "state" file (`.monitor_state.json`) listing the files it saw on the
last run. Each new run compares the current directory contents against that
state file to figure out what's new, then updates the state file for next
time. This kept the script simple, dependency-free, and easy to run
repeatedly (e.g. via cron or a CI job) without needing a database or a
background process.

## 2. If you had an extra hour, what would you improve or add?

- Add recursive scanning of subdirectories, not just the top-level folder.
- Add unit tests (using `unittest` or `pytest`) for the comparison logic,
  so the "new file" detection is verifiable without manually creating files.
- Extend the CI pipeline to also run those unit tests, not just lint/compile
  checks.
- Add a `--watch` mode using the `watchdog` library for real-time
  monitoring, as an alternative to the one-shot scan.
- Detect file modifications and deletions in addition to new files.

## 3. Have you had any hands-on experience with cloud platforms (AWS, GCP, Azure)? Describe briefly.

Yes — I have hands-on experience primarily with AWS, backed by multiple AWS
certifications. I've built and documented projects including a blue-green
deployment workflow using Elastic Beanstalk for a Node.js/PostgreSQL
application, an ECS Fargate CI/CD pipeline, and a serverless scheduler using
Lambda and EventBridge. I've also worked with core services like EC2, S3,
Route 53, and IAM, and explored disaster recovery strategies (backup &
restore, pilot light, warm standby, multi-site). Most of my learning has
been console-first and project-driven, with everything documented and
published on GitHub.

## Note on AI assistance

I used Claude (Anthropic's AI assistant) to help scaffold the directory
monitor script, the CI workflow, and this write-up. I reviewed, tested, and
understand the code before submitting — the comparison logic, the state
file approach, and the CI steps are all things I can explain and modify
myself.
