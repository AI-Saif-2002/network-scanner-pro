import socket
import time
import psutil
import requests


def get_hostname():
    return socket.gethostname()


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "Unknown"


def get_public_ip():
    try:
        response = requests.get("https://api.ipify.org", timeout=5)
        return response.text
    except Exception:
        return "Unavailable"


def get_network_counters():
    net = psutil.net_io_counters()
    return {
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv,
        "packets_sent": net.packets_sent,
        "packets_recv": net.packets_recv
    }


def get_network_speed(interval=1):
    old = get_network_counters()
    time.sleep(interval)
    new = get_network_counters()

    upload_speed = (new["bytes_sent"] - old["bytes_sent"]) / interval
    download_speed = (new["bytes_recv"] - old["bytes_recv"]) / interval

    return {
        "upload_kbps": round(upload_speed / 1024, 2),
        "download_kbps": round(download_speed / 1024, 2),
        "total_sent_mb": round(new["bytes_sent"] / (1024 * 1024), 2),
        "total_recv_mb": round(new["bytes_recv"] / (1024 * 1024), 2),
    }


def get_active_interfaces():
    interfaces = psutil.net_if_addrs()
    result = []

    for name, addresses in interfaces.items():
        for addr in addresses:
            if addr.family == socket.AF_INET:
                result.append({
                    "interface": name,
                    "ip": addr.address,
                    "netmask": addr.netmask
                })

    return result