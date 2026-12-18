# evasion/proxy_rotator.py
import random
import urllib.request


SOURCES = [
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=5000&country=all&ssl=all&anonymity=all",
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks5&timeout=5000&country=all&ssl=all&anonymity=all",
]


class ProxyRotator:
    def __init__(self, path=None, auto_fetch=True):
        self.proxies = []
        self.bad = set()
        self._idx = 0

        self._load_file(path)

        if not self.proxies and auto_fetch:
            self.proxies = self._fetch_public()

        random.shuffle(self.proxies)

    def _load_file(self, path):
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    if "://" not in line:
                        line = "http://" + line
                    self.proxies.append(line)
        except FileNotFoundError:
            print(f"[!] proxy file not found: {path}")

    def _fetch_public(self):
        out = []
        for url in SOURCES:
            try:
                req = urllib.request.Request(
                    url, headers={"User-Agent": "Mozilla/5.0"}
                )
                with urllib.request.urlopen(req, timeout=5) as r:
                    text = r.read().decode("utf-8", "ignore")

                proto = "socks5" if "socks5" in url else "http"

                for line in text.splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    if "://" not in line:
                        line = f"{proto}://{line}"
                    out.append(line)
            except Exception:
                pass

        if out:
            print(f"[+] fetched {len(out)} free proxies")

        return out

    def get(self):
        n = len(self.proxies)
        if n == 0:
            return None

        for _ in range(n):
            p = self.proxies[self._idx % n]
            self._idx += 1
            if p not in self.bad:
                return p

        return None

    def mark_bad(self, proxy):
        if proxy:
            self.bad.add(proxy)

    def has(self):
        return bool(self.proxies)