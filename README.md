# File Monitoring PoC (Cybersecurity)

This project demonstrates a Python-based proof of concept for monitoring
local file activity.

## What it does
- Detects file creation, modification, movement, and deletion
- Generates logs for each event

## Cybersecurity usage
Such logs are used in:
- Data Loss Prevention (DLP)
- User Behavior Analysis (UBA)
- Insider Threat Detection

## How to run
pip install -r requirements.txt  
python monitor.py

Modify files inside the `monitored_folder` directory and check logs in `logs/file_activity.log`.