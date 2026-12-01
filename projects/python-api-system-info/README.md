# Python API & System Information Collector

## Overview
A beginner-friendly Python automation project that retrieves data from a public API and executes Linux commands to collect basic system information.

## Concepts Used
- Python JSON handling
- REST API requests using `requests`
- HTTP status codes
- `subprocess` for running Linux commands
- Python functions
- Exception handling
- Command output capture

## Information Collected
### API
- Name
- Email
- City

### Linux
- Hostname
- System uptime
- Disk usage

## Requirements
- Python 3
- `requests` library
- Linux environment

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
```

## Run

```bash
python3 system_info.py
```

## Learning Outcome
Learned how Python can interact with external APIs, process JSON data, execute Linux commands and handle failures through exception handling.

## Future Improvements
- Fetch more API information
- Monitor additional system resources
- Save reports to files
- Add logging
- Add command timeouts and more robust error handling
