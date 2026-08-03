import subprocess
import re
import time
from collections import defaultdict
from database import insert_alert
from firewall import block_ip

FAILED_THRESHOLD = 5
TIME_WINDOW = 60  # Sliding observation window length restriction in seconds

# Memory tracker array mapping timestamps to specific attacking profiles
failure_tracker = defaultdict(list)

# Regex targeting failed authentication strings streamed inside modern systemd environments
ssh_failed_pattern = re.compile(r"Failed password for .* from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})")

def monitor_logs():
    # Invoke a subprocess pipeline calling journalctl to hook directly into live (-f) SSH logs
    cmd = ["journalctl", "-u", "ssh", "-f", "-n", "0"]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True)
    
    print("[*] Modern Journald SIEM Engine Online. Ingesting network telemetry events...")
    
    while True:
        line = process.stdout.readline()
        if not line:
            continue
            
        match = ssh_failed_pattern.search(line)
        if match:
            attacker_ip = match.group(1)
            #current_time = time.time()
            if attacker_ip in ["127.0.0.1", "172.31.13.78"]:
                continue
            
            # Register current failure state occurrence
            current_time = time.time()
            failure_tracker[attacker_ip].append(current_time)
            
            # Maintenance Step: Prune historical failures older than our 60-second window constraint
            failure_tracker[attacker_ip] = [t for t in failure_tracker[attacker_ip] if current_time - t <= TIME_WINDOW]
            
            # If the tracking array contains 5 or more logs, a brute force signature is confirmed
            if len(failure_tracker[attacker_ip]) >= FAILED_THRESHOLD:
                print(f"[!] Threat Confirmed! Triggering active SOAR response block on: {attacker_ip}")
                
                # Orchestrate active defenses and datastore entries
                insert_alert(attacker_ip, "SSH Brute Force")
                block_ip(attacker_ip)
                
                # Flush memory tracking references for this IP to prevent rapid loop triggers
                del failure_tracker[attacker_ip]

if __name__ == "__main__":
    monitor_logs()
