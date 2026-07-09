# System Profile Inventory Script

## Overview
A lightweight, efficient Python automation tool designed for Systems Administrators to instantly audit a host machine's hardware, operating system specifications, and core network configurations. The script compiles raw system environment metrics and automatically exports the data into a clean, structured Markdown inventory report.

## Features
* **OS Diagnostics:** Extracts OS type, release versions, build details, and system architecture types.
* **Hardware Inventory:** Identifies total physical CPU cores, logical thread counts, and total installed RAM (converted cleanly to GB).
* **Network Verification:** Captures the system hostname and determines the primary local IPv4 address using active socket data.
* **Automated Reporting:** Generates a deployment-ready, human-readable Markdown file (`system_profile.md`).

## Prerequisites & Installation
This script utilizes Python 3 and the third-party `psutil` library to safely pull system hardware metrics.

```bash
# Install required dependencies
python -m pip install psutil
