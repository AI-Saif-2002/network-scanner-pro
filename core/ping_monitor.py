import platform
import subprocess


def ping_host(host="8.8.8.8"):
    try:
        param = "-n" if platform.system().lower() == "windows" else "-c"

        result = subprocess.run(
            ["ping", param, "1", host],
            capture_output=True,
            text=True,
            timeout=5
        )

        return result.returncode == 0
    except Exception:
        return False


def check_targets():
    targets = {
        "Google DNS": "8.8.8.8",
        "Cloudflare DNS": "1.1.1.1",
        "Google": "google.com"
    }

    results = []

    for name, host in targets.items():
        results.append({
            "target": name,
            "host": host,
            "status": "Online" if ping_host(host) else "Offline"
        })

    return results