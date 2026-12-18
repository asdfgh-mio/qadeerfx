# core/portscan.py — lightweight network/service recon
# TCP connect scan + banner grab, pure stdlib

import socket
import concurrent.futures
from urllib.parse import urlparse

COMMON_PORTS = {
    21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp", 53: "dns",
    80: "http", 110: "pop3", 143: "imap", 443: "https",
    465: "smtps", 587: "submission", 993: "imaps", 995: "pop3s",
    1433: "mssql", 1521: "oracle", 3000: "dev-http", 3306: "mysql",
    3389: "rdp", 5000: "dev-http", 5432: "postgres", 5900: "vnc",
    6379: "redis", 8000: "http-alt", 8080: "http-alt", 8443: "https-alt",
    9000: "http-alt", 9200: "elasticsearch", 27017: "mongodb",
}


def resolve(host):
    try:
        return socket.gethostbyname(host)
    except Exception:
        return None


def grab_banner(ip, port, timeout=2.5):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((ip, port))
        try:
            s.send(b"\r\n")
            banner = s.recv(256).decode(errors="ignore").strip()
        except Exception:
            banner = ""
        s.close()
        return True, banner
    except Exception:
        return False, ""


def scan_port(ip, port):
    open_, banner = grab_banner(ip, port)
    if open_:
        service = COMMON_PORTS.get(port, "unknown")
        return (port, service, banner)
    return None


def scan(target_url, extra_ports=None, workers=40, verbose=True):
    """
    TCP-connect scan over common + extra ports.
    Returns list of (port, service_guess, banner).
    """
    parsed = urlparse(target_url if target_url.startswith("http") else "https://" + target_url)
    host = parsed.hostname

    ip = resolve(host)
    if not ip:
        if verbose:
            print(f"[portscan] could not resolve {host}")
        return []

    ports = set(COMMON_PORTS.keys())
    if extra_ports:
        ports |= set(extra_ports)

    if verbose:
        print(f"[portscan] {host} → {ip}")
        print(f"[portscan] probing {len(ports)} ports (timeout 2.5s, {workers} workers)...")

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futures = {ex.submit(scan_port, ip, p): p for p in ports}
        for fut in concurrent.futures.as_completed(futures):
            r = fut.result()
            if r:
                results.append(r)

    results.sort(key=lambda x: x[0])

    if verbose:
        if results:
            print(f"[portscan] {len(results)} open ports:")
            for port, service, banner in results:
                b = f" | banner: {banner[:60]}" if banner else ""
                print(f"    {port:<6} {service:<14}{b}")
        else:
            print("[portscan] no open ports found (likely behind proxy/edge — only 443 reachable)")
        print()

    return results
