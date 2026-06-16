import socket
import subprocess
import platform
import re


def get_network_prefix():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()

        parts = local_ip.split(".")
        return ".".join(parts[:3]) + "."
    except Exception:
        return "192.168.1."


def ping_ip(ip):
    param = "-n" if platform.system().lower() == "windows" else "-c"

    try:
        result = subprocess.run(
            ["ping", param, "1", "-w", "500", ip],
            capture_output=True,
            text=True
        )
        return result.returncode == 0
    except Exception:
        return False


def get_mac_from_arp(ip):
    try:
        output = subprocess.check_output("arp -a", shell=True, text=True)

        for line in output.splitlines():
            if ip in line:
                mac_match = re.search(r"([0-9a-fA-F]{2}[-:]){5}[0-9a-fA-F]{2}", line)
                if mac_match:
                    return mac_match.group(0)
        return "Unknown"
    except Exception:
        return "Unknown"


def scan_devices(start=1, end=254):
    prefix = get_network_prefix()
    devices = []

    for i in range(start, end + 1):
        ip = prefix + str(i)

        if ping_ip(ip):
            devices.append({
                "ip": ip,
                "mac": get_mac_from_arp(ip),
                "status": "Online"
            })

    return devices