# Automation Templates

Prompt templates for AI-assisted automation: CLI scripts, workflow tools, and scheduled tasks.

## 1. CLI Script Template

```
Write a bash script that [DOES WHAT].

Arguments/flags: [--input, --output, --verbose, etc.]
Dependencies: [COMMANDS NEEDED - e.g., jq, curl, aws]

Requirements:
- Check dependencies at start: `which jq || { echo "jq required"; exit 1; }`
- Error handling with exit codes
- Usage message: `script.sh --help`
- Logging: timestamps to stderr
- Idempotent: safe to run multiple times

Example:
#!/usr/bin/env bash
set -euo pipefail

# Parse arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --input) INPUT="$2"; shift 2 ;;
        --help) echo "Usage: $0 [options]"; exit 0 ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

# Main logic
echo "[$(date)] Starting with input: $INPUT"
# ... do work
echo "[$(date)] Done"
```

## 2. Python Script Template (Automation)

```
Write a Python automation script that [DOES WHAT].

Inputs: [DATA SOURCE OR ARGUMENTS]
Output: [WHERE RESULTS GO - file, database, email, etc.]

Requirements:
- Use standard library only when possible (no heavy deps)
- Accept command-line arguments via argparse
- Handle errors gracefully
- Log progress to a file or stdout
- Idempotent where possible

Structure:
#!/usr/bin/env python3
import argparse
import sys
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")

def main():
    parser = argparse.ArgumentParser(description="[WHAT THE SCRIPT DOES]")
    parser.add_argument("--input", required=True, help="[DESCRIPTION]")
    parser.add_argument("--output", default="output.txt", help="[DESCRIPTION]")
    args = parser.parse_args()

    # ... do work

if __name__ == "__main__":
    main()
```

## 3. Zapier/No-Code Integration Template

```
Create a Zapier/Make/Automation workflow that [DOES WHAT].

Trigger: [WHAT STARTS THE WORKFLOW - e.g., new form submission]
Actions: [WHAT HAPPENS - e.g., send email, update spreadsheet, create task]

Details:
- Trigger conditions: [WHEN exactly does it fire?]
- Action mapping: [HOW INPUTS MAP TO OUTPUTS]
- Error handling: [WHAT IF ACTION FAILS?]
- Testing: [HOW TO VERIFY]

Note: AI can help draft the mapping steps and error paths.
```

## 4. GitHub Actions Template

```
Create a GitHub Actions workflow that [DOES WHAT].

Trigger: [ON push/on pull_request/schedule]

Jobs:
- [JOB NAME]: [WHAT IT DOES]
  Runs on: [ubuntu-latest/windows-latest/macOS-latest]
  Steps:
  - [STEP 1]: [CHECKOUT, SETUP, etc.]
  - [STEP 2]: [RUN COMMAND OR ACTION]
  - [STEP 3]: [VERIFY OR DEPLOY]

Environment variables: [ANY NEEDED SECRETS/CONFIG]
```

## 5. Scheduled Task Template

```
Schedule a recurring task to [DO WHAT] using [CRON/CRONTAB/Windows Task Scheduler].

Cron expression: [EXPRESSION - e.g., "0 2 * * 1" for Monday 2am]
Command: [FULL PATH TO SCRIPT]

Requirements:
- Log output to file: `>> /var/log/mytask.log 2>&1`
- Email on failure (configured via cron MAILTO)
- Verify timezone is set correctly
- Test manually first before relying on schedule

Example (crontab):
0 2 * * 1 /path/to/script.sh >> /var/log/script.log 2>&1
```