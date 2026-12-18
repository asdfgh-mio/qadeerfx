# core/stats.py
import threading
import time


class Stats:
    def __init__(self):
        self._lock = threading.Lock()
        self.sent = 0
        self.ok = 0
        self.err = 0
        self.start = time.time()
        self._stop = False

    def hit(self, ok=False):
        with self._lock:
            self.sent += 1
            if ok:
                self.ok += 1
            else:
                self.err += 1

    def stop(self):
        self._stop = True

    def report(self, interval=2):
        while not self._stop:
            time.sleep(interval)
            with self._lock:
                s, o, e = self.sent, self.ok, self.err
            elapsed = max(time.time() - self.start, 0.1)
            rps = s / elapsed
            print(
                f"\r[stats] sent={s} ok={o} err={e} rps={rps:.1f}",
                end="",
                flush=True,
            )
        print()