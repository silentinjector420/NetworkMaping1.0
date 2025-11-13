# silentinjector420 — Simulated Scanner (Demo only)

**Important:** This project is a *simulation* meant for educational/demo aesthetics only.  
It does **not** perform any real network scanning or probing, and will not connect to remote hosts.  
Do **not** use this tool for unauthorized scanning. Always have permission.

## What this project contains
- `silentinjector420.py` — main Python script. **Simulated** scanner: shows matrix-like UI, percentage progress, fake findings, and writes a report.
- `report/` — directory where the simulated scan report(s) will be written.
- `assets/` — contains optional ASCII/logo files.
- `LICENSE` — MIT

## Usage (Kali Linux / any Linux terminal)
```bash
# unzip (if zipped), then run:
python3 silentinjector420.py --target example.com --report-name quickscan.txt
```
The tool will **simulate** a scan and write `report/<report-name>` when finished.

## Notes
This is intentionally non-networking for safety. If you want to integrate real scanning tools (like `nmap`) for authorized security work,
use them directly and ensure you have permission. This repository is only for UI/UX and reporting aesthetics.
