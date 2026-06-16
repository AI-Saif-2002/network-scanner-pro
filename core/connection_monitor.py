import psutil


def get_active_connections(limit=50):
    connections = []

    for conn in psutil.net_connections(kind="inet"):
        try:
            process_name = "Unknown"

            if conn.pid:
                process = psutil.Process(conn.pid)
                process_name = process.name()

            connections.append({
                "process": process_name,
                "pid": conn.pid,
                "local_address": f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else "",
                "remote_address": f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "",
                "status": conn.status
            })

        except Exception:
            continue

    return connections[:limit]