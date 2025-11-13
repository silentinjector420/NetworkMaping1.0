
#!/usr/bin/env python3
"""silentinjector420 - simulated "Nmap-like" scanner UI (safe demo)

This script does NOT perform network scanning. It only simulates progress, matrix effects,
and writes a text report into the report/ directory.

Usage:
    python3 silentinjector420.py --target example.com --report-name report1.txt
"""

import sys
import argparse
import os
import time
import random
from datetime import datetime

REPORT_DIR = os.path.join(os.path.dirname(__file__), "report")

FAKE_SERVICES = [
    ("22/tcp", "ssh", "OpenSSH 7.9p1 Ubuntu"),
    ("80/tcp", "http", "Apache httpd 2.4.29"),
    ("443/tcp", "https", "nginx 1.14.0"),
    ("3306/tcp", "mysql", "MySQL 5.7"),
    ("8080/tcp", "http-proxy", "Jetty 9.4"),
    ("53/udp", "dns", "BIND 9.11"),
    ("139/tcp", "netbios-ssn", "Samba smbd 4.7"),
    ("445/tcp", "microsoft-ds", "Windows SMB"),
]

ASCII_LOGO = r'''
   _____ _ _       _       _       _       _       _           
  / ____(_) |     (_)     | |     (_)     | |     (_)          
 | (___  _| | ___  _  __ _| | ___  _  __ _| |__    _  ___  ___ 
  \___ \| | |/ _ \| |/ _` | |/ _ \| |/ _` | '_ \  | |/ _ \/ __|
  ____) | | | (_) | | (_| | | (_) | | (_| | |_) | | |  __/\__ \
 |_____/|_|_|\___/|_|\__, |_|\___/|_|\__,_|_.__/  |_|\___||___/
                       __/ |                                      
                      |___/                                       
   silentinjector420  —  simulated scanner (demo)
'''

def matrix_stream(duration=3.0, width=60):
    # Matrix-like falling chars for `duration` seconds
    chars = "01{}[]()<>/\|@#$%&*abcdefghijklmnopqrstuvwxyz"
    start = time.time()
    while time.time() - start < duration:
        line = ''.join(random.choice(chars) for _ in range(width))
        print("\x1b[32m" + line + "\x1b[0m")
        time.sleep(0.08)

def progress_bar(total_steps, prefix='Scanning'):
    for i in range(total_steps+1):
        pct = int(i/total_steps*100)
        bars = int(pct/2)
        sys.stdout.write(f"\r{prefix}: [{'#'*bars}{'.'*(50-bars)}] {pct}%")
        sys.stdout.flush()
        time.sleep(0.07 + random.random()*0.05)
    print()

def generate_fake_findings(target, intensity=3):
    findings = []
    random.seed(hash(target) & 0xffffffff)
    ports = random.sample(FAKE_SERVICES, k=min(len(FAKE_SERVICES), intensity+2))
    for port, svc, banner in ports:
        open_or_closed = random.choices(["open","filtered","closed"], weights=[60,25,15])[0]
        if open_or_closed != "closed":
            vuln_score = random.randint(1, 9)
            findings.append({
                "port": port,
                "service": svc,
                "banner": banner,
                "state": open_or_closed,
                "vuln_score": vuln_score,
                "description": f"Potential misconfiguration or outdated {svc} ({banner})"
            })
    return findings

def write_report(report_path, target, findings, duration_seconds):
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, 'w') as f:
        f.write("silentinjector420 - simulated scan report\n")
        f.write(f"Target: {target}\n")
        f.write(f"Scan time: {datetime.utcnow().isoformat()} UTC\n")
        f.write(f"Duration: {duration_seconds:.1f} seconds\n")
        f.write("-"*60 + "\n\n")
        if not findings:
            f.write("No open services found (simulation).\n")
        else:
            for idx, it in enumerate(findings, 1):
                f.write(f"#{idx} - Port: {it['port']}  Service: {it['service']}\n")
                f.write(f"    State : {it['state']}\n")
                f.write(f"    Banner: {it['banner']}\n")
                f.write(f"    Severity score (simulated): {it['vuln_score']}/10\n")
                f.write(f"    Notes  : {it['description']}\n")
                f.write("\n")
        f.write("-"*60 + "\n")
        f.write("Disclaimer: This report is a simulated output. Use authorized tools for real scans.\n")

def main():
    parser = argparse.ArgumentParser(description="silentinjector420 — simulated scanner (safe demo)")
    parser.add_argument("--target", required=True, help="Target hostname or IP (no real network actions are performed)")
    parser.add_argument("--report-name", default=None, help="Report filename to write into report/ (default: timestamped)")
    parser.add_argument("--intensity", type=int, default=3, help="Number of fake findings (1-6)")
    args = parser.parse_args()

    if args.intensity < 1: args.intensity = 1
    if args.intensity > 6: args.intensity = 6

    print(ASCII_LOGO)
    print("\n[!] Starting simulated scan — THIS IS A SAFE DEMO (no network activity)\n")
    start = time.time()

    # Matrix intro
    matrix_stream(duration=2.2, width=80)

    # Simulated phases
    phases = ["DNS lookup", "Port sweep", "Service detection", "Vulnerability analysis", "Finalizing"]
    total = len(phases)*20
    step = 0
    for p in phases:
        print(f"\n-- {p} --")
        progress_bar(20, prefix=p)
        # small matrix sprinkle
        matrix_stream(duration=0.4, width=60)

    findings = generate_fake_findings(args.target, intensity=args.intensity)
    duration = time.time() - start

    print("\n[+] Scan complete. Generating report...")
    # report path
    if args.report_name:
        report_name = args.report_name
    else:
        report_name = f"report_{int(time.time())}.txt"
    report_path = os.path.join(REPORT_DIR, report_name)
    write_report(report_path, args.target, findings, duration)

    print(f"[+] Report saved to: {report_path}")
    print("[*] Done. Remember: this is a simulated scan for demo/aesthetic purposes only.")

if __name__ == '__main__':
    main()
