import subprocess

def block_ip(ip):
    """Uses OS subprocess boundaries to append dropping rules to the kernel routing framework."""
    try:
        # Create a clean isolation firewall table zone if missing
        subprocess.run("sudo nft add table inet mini_soc", shell=True, check=True)
        subprocess.run(r"sudo nft add chain inet mini_soc input { type filter hook input priority 0 \; policy accept \; }", shell=True, check=True)
        
        # Verify if an identical drop rule is already active to prevent rule duplication
        check_cmd = f"sudo nft list chain inet mini_soc input | grep {ip}"
        result = subprocess.run(check_cmd, shell=True, capture_output=True, text=True)
        
        if ip not in result.stdout:
            # Append an explicit drop rule targeting traffic sourced from the malicious address
            block_cmd = f"sudo nft add rule inet mini_soc input ip saddr {ip} drop"
            subprocess.run(block_cmd, shell=True, check=True)
            print(f"[+] Modern SOAR Block Executed via nftables: Dropped traffic from {ip}")
        else:
            print(f"[*] Address tracker shows {ip} already stands isolated inside netfilter.")
            
    except Exception as e:
        print(f"[-] Critical Error mutating kernel nftables firewall configurations: {e}")
