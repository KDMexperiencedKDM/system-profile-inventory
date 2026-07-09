import os
import platform
import socket
import psutil

def gather_system_profile():
    print("Analyzing system architecture... Please wait...")
    
    # 1. Gather Operating System Details
    os_name = platform.system()
    os_release = platform.release()
    os_version = platform.version()
    architecture = platform.machine()
    
    # 2. Gather Hardware Information
    hostname = socket.gethostname()
    cpu_count = psutil.cpu_count(logical=False) # Physical cores
    logical_cpu_count = psutil.cpu_count(logical=True) # Thread count
    
    # Total memory converted from bytes to Gigabytes
    total_ram_bytes = psutil.virtual_memory().total
    total_ram_gb = round(total_ram_bytes / (1024 ** 3), 2)
    
    # 3. Gather Network Information
    try:
        # Gets the primary local IP address
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        local_ip = "127.0.0.1 (Loopback/No Internet)"

    # 4. Generate the Markdown Content
    report = f"""# System Profile Inventory Report
Generated automatically via Python script.

## General Information
* **Hostname:** {hostname}
* **OS Type:** {os_name}
* **OS Release version:** {os_release}
* **OS Build Detail:** {os_version}
* **Architecture:** {architecture}

## Hardware Specifications
* **Physical CPU Cores:** {cpu_count}
* **Logical Threads:** {logical_cpu_count}
* **Total Installed RAM:** {total_ram_gb} GB

## Network Status
* **Primary IPv4 Address:** {local_ip}
"""
    return report

def save_report(content, filename="system_profile.md"):
    # Open file in 'write' mode with UTF-8 encoding
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"\n[Success] Profile report generated and saved to: {os.path.abspath(filename)}")

if __name__ == "__main__":
    # This ensures the script only runs if executed directly
    profile_data = gather_system_profile()
    save_report(profile_data)